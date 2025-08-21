#!/bin/bash

# Check if user is in docker group
if groups $USER | grep -q docker; then
    DOCKER_CMD="docker"
else
    DOCKER_CMD="sudo docker"
fi

case "$1" in
    start)
        echo "Starting MongoDB..."
        $DOCKER_CMD run -d --name mongodb -p 27017:27017 mongo:latest
        echo "MongoDB started on port 27017"
        ;;
    stop)
        echo "Stopping MongoDB..."
        $DOCKER_CMD stop mongodb
        $DOCKER_CMD rm mongodb
        echo "MongoDB stopped and removed"
        ;;
    restart)
        echo "Restarting MongoDB..."
        $DOCKER_CMD restart mongodb
        echo "MongoDB restarted"
        ;;
    status)
        echo "MongoDB status:"
        $DOCKER_CMD ps -a | grep mongodb
        ;;
    logs)
        echo "MongoDB logs:"
        $DOCKER_CMD logs mongodb
        ;;
    shell)
        echo "Connecting to MongoDB shell..."
        $DOCKER_CMD exec -it mongodb mongosh
        ;;
    *)
        echo "Usage: $0 {start|stop|restart|status|logs|shell}"
        echo "  start   - Start MongoDB container"
        echo "  stop    - Stop and remove MongoDB container"
        echo "  restart - Restart MongoDB container"
        echo "  status  - Show MongoDB container status"
        echo "  logs    - Show MongoDB logs"
        echo "  shell   - Connect to MongoDB shell"
        exit 1
        ;;
esac
