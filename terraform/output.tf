output "alb_dns" {
  description = "ALB DNS name to reach the service"
  value       = aws_lb.alb.dns_name
}

output "cluster_name" {
  value = aws_ecs_cluster.cluster.name
}
