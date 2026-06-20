cmake_minimum_required(VERSION 3.22)

#
# This file is generated only once,
# and is not re-generated if converter is called multiple times.
#
# User is free to modify the file as much as necessary
#

# Setup compiler settings
set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_C_EXTENSIONS ON)


# Define the build type
if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE "Debug")
endif()

# Set the project name
set(CMAKE_PROJECT_NAME stm32_Balance_Car_HAL)

# Enable compile command to ease indexing with e.g. clangd
set(CMAKE_EXPORT_COMPILE_COMMANDS TRUE)

# Core project settings
project(${CMAKE_PROJECT_NAME})
message("Build type: " ${CMAKE_BUILD_TYPE})

# Enable CMake support for ASM and C languages
enable_language(C ASM)

# Create an executable object type
add_executable(${CMAKE_PROJECT_NAME})

# Add STM32CubeMX generated sources
add_subdirectory(cmake/stm32cubemx)

# Link directories setup
target_link_directories(${CMAKE_PROJECT_NAME} PRIVATE
    # Add user defined library search paths
)

file(GLOB_RECURSE APP_SOURCES CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/APP/*.c")
file(GLOB_RECURSE BSP_SOURCES CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/BSP/*.c")

message(STATUS "APP_SOURCES = ${APP_SOURCES}")
message(STATUS "BSP_SOURCES = ${BSP_SOURCES}")

# Add sources to executable
target_sources(${CMAKE_PROJECT_NAME} PRIVATE
    # Add user sources here
    ${APP_SOURCES}
    ${BSP_SOURCES}
)

# Add include paths
target_include_directories(${CMAKE_PROJECT_NAME} PRIVATE
    # Add user defined include paths
    ${CMAKE_SOURCE_DIR}/APP
    ${CMAKE_SOURCE_DIR}/APP/APPK210
    ${CMAKE_SOURCE_DIR}/APP/APPLidar
    ${CMAKE_SOURCE_DIR}/APP/filter
    ${CMAKE_SOURCE_DIR}/APP/KF
    ${CMAKE_SOURCE_DIR}/APP/mode
    ${CMAKE_SOURCE_DIR}/APP/OLED_Show
    ${CMAKE_SOURCE_DIR}/APP/PID
    ${CMAKE_SOURCE_DIR}/BSP
    ${CMAKE_SOURCE_DIR}/BSP/Battery
    ${CMAKE_SOURCE_DIR}/BSP/Beep
    ${CMAKE_SOURCE_DIR}/BSP/Bluetooth
    ${CMAKE_SOURCE_DIR}/BSP/CCD
    ${CMAKE_SOURCE_DIR}/BSP/delay
    ${CMAKE_SOURCE_DIR}/BSP/ElE_Track
    ${CMAKE_SOURCE_DIR}/BSP/Enconder
    ${CMAKE_SOURCE_DIR}/BSP/IIC_Software
    ${CMAKE_SOURCE_DIR}/BSP/INT_Sever
    ${CMAKE_SOURCE_DIR}/BSP/IRtracking
    ${CMAKE_SOURCE_DIR}/BSP/k210
    ${CMAKE_SOURCE_DIR}/BSP/Key
    ${CMAKE_SOURCE_DIR}/BSP/LED
    ${CMAKE_SOURCE_DIR}/BSP/Lidar
    ${CMAKE_SOURCE_DIR}/BSP/Motor
    ${CMAKE_SOURCE_DIR}/BSP/MPU6050
    ${CMAKE_SOURCE_DIR}/BSP/MPU6050/DMP
    ${CMAKE_SOURCE_DIR}/BSP/OLED
    ${CMAKE_SOURCE_DIR}/BSP/PS2
    ${CMAKE_SOURCE_DIR}/BSP/Timer
    ${CMAKE_SOURCE_DIR}/BSP/Ultrasonic
    ${CMAKE_SOURCE_DIR}/BSP/Usart1
)

# Add project symbols (macros)
target_compile_definitions(${CMAKE_PROJECT_NAME} PRIVATE
    # Add user defined symbols
)

# Remove wrong libob.a library dependency when using cpp files
list(REMOVE_ITEM CMAKE_C_IMPLICIT_LINK_LIBRARIES ob)

# Add linked libraries
target_link_libraries(${CMAKE_PROJECT_NAME}
    stm32cubemx

    # Add user defined libraries
)
