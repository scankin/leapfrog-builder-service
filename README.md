# leapfrog-builder-service
Python service to handle the deployment of opentofu/terraform configurations.

Part of a side project to build a self service infrastructure platform.

## TODO
- Dynamic mapping for repository urls (currently have a single example repo for testing as an environment variable)
- Create API for passing in module variables
- EXTERNAL DEPENDENCY: Need to create tf module for test deployments

## Dependencies
- [OpenTofu]("https://opentofu.org/docs/intro/install/")
- [Git]("https://git-scm.com/install/")