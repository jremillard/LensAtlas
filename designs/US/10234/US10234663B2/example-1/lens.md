# Zoom lens, 19 elements, 9.27 to 130.95 mm, f/4.12 to 5.77

- lens: US10234663B2/example-1
- source: US10234663B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 130.95
- f_number: 4.12 to 5.77
- half_field_deg: 42.66 to 3.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical device, and
method of manufacturing variable power optical system". It has 19 elements and 3 aspheric surfaces.
The focal length is 9.27 to 130.95 mm at f/4.12 to 5.77, with a half field of 42.66 to 3.35 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d16 | d28 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 4.12 | 42.66043 | 2.1 | 24.15923 | 4.86826 | 2.25 | 1.5 | 13.939373 |
| 2 | 60.49999 | 5.77 | 7.22371 | 36.64491 | 5.26241 | 4.21826 | 2.9 | 29.01348 | 14.901613 |
| 3 | 130.94999 | 5.77 | 3.35343 | 46.82787 | 2.2 | 1.8 | 5.31826 | 34.90774 | 14.938995 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.6506 | 1.635 | 1.95 / 29.37 | element 1 |
| 2 | 41.9822 | 8.2991 | 1.49782 / 82.57 | element 2 |
| 3 | -344.6351 | 0.1 | air |  |
| 4 | 45.0112 | 4.7994 | 1.83481 / 42.73 | element 3 |
| 5 | 373.7571 | d5 | air |  |
| 6 | 345.5995 | 1 | 1.851348 / 40.1 | element 4, asphere |
| 7 | 9.1082 | 4.2862 | air |  |
| 8 | -21.4543 | 1 | 1.90366 / 31.27 | element 5 |
| 9 | 38.9573 | 0.742 | air |  |
| 10 | 26.9213 | 4.0891 | 1.80809 / 22.74 | element 6 |
| 11 | -12.612 | 1 | 1.883 / 40.66 | element 7 |
| 12 | -42.4301 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 29.6793 | 1 | 1.883 / 40.66 | element 8 |
| 15 | 15.0612 | 3.3397 | 1.59319 / 67.9 | element 9 |
| 16 | -42.4934 | d16 | air |  |
| 17 | 12.5743 | 8.9691 | 1.717 / 47.97 | element 10 |
| 18 | -33.1381 | 1 | 1.883 / 40.66 | element 11 |
| 19 | 10.7605 | 2 | air |  |
| 20 | 19.2566 | 3.2971 | 1.5168 / 63.88 | element 12 |
| 21 | -11.7331 | 1 | 1.85026 / 32.35 | element 13 |
| 22 | -20.857 | 1.5 | air |  |
| 23 | -40.3315 | 1 | 1.95 / 29.37 | element 14 |
| 24 | 11.6425 | 3.485 | 1.6727 / 32.18 | element 15 |
| 25 | -26.8269 | 0.1735 | air |  |
| 26 | 33.9424 | 5.2543 | 1.58144 / 40.98 | element 16 |
| 27 | -8.0332 | 1 | 1.820798 / 42.71 | element 17 |
| 28 | -31.119 | d28 | air | asphere |
| 29 | -40 | 2.0872 | 1.49782 / 82.57 | element 18 |
| 30 | -16.7056 | 1 | 1.83441 / 37.28 | element 19 |
| 31 | -21.8116 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 10 | 3.74799E-05 | -8.44116E-08 | -3.25426E-09 | 4.01677E-11 | -1.7526E-13 |
| 28 | 0 | -7.5215E-05 | -3.56328E-07 | 1.74159E-09 | -3.33007E-11 | 0 |
| 31 | 0 | 2.74991E-05 | -2.52954E-09 | -1.90467E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.93934 | mm | 0.0558 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.66043 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 60.49999 | mm | 0.242 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.90154 | mm | 0.0596 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 130.94999 | mm | 0.524 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.93894 | mm | 0.0655 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
