# Zoom lens, 19 elements, 9.27 to 130.952 mm, f/4.12 to 5.81

- lens: US10234663B2/example-2
- source: US10234663B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 130.952
- f_number: 4.12 to 5.81
- half_field_deg: 42.67 to 3.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical device, and
method of manufacturing variable power optical system". It has 19 elements and 3 aspheric surfaces.
The focal length is 9.27 to 130.952 mm at f/4.12 to 5.81, with a half field of 42.67 to 3.42
degrees. The table gives 3 positions.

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
| 1 | 9.27006 | 4.12 | 42.67385 | 2.1 | 23.62886 | 2.4061 | 3.89404 | 1.5 | 13.93882 |
| 2 | 60.50093 | 5.77 | 7.37624 | 37.01608 | 5.00952 | 3.40014 | 2.9 | 16.70292 | 26.921823 |
| 3 | 130.95187 | 5.81 | 3.41696 | 47.51778 | 2.2 | 1.8 | 4.50014 | 20.53836 | 28.938088 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.5341 | 1.635 | 1.95 / 29.37 | element 1 |
| 2 | 42.4212 | 8.4111 | 1.49782 / 82.57 | element 2 |
| 3 | -315.7583 | 0.1 | air |  |
| 4 | 44.6738 | 4.8257 | 1.83481 / 42.73 | element 3 |
| 5 | 329.2991 | d5 | air |  |
| 6 | 500 | 1 | 1.851348 / 40.1 | element 4, asphere |
| 7 | 9.1215 | 4.1187 | air |  |
| 8 | -36.3703 | 1 | 1.90366 / 31.27 | element 5 |
| 9 | 36.831 | 0.5585 | air |  |
| 10 | 20.9196 | 4.4577 | 1.80809 / 22.74 | element 6 |
| 11 | -11.3592 | 1 | 1.883 / 40.66 | element 7 |
| 12 | 231.482 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 27.6206 | 1 | 1.883 / 40.66 | element 8 |
| 15 | 13.6993 | 3.2013 | 1.59319 / 67.9 | element 9 |
| 16 | -42.3833 | d16 | air |  |
| 17 | 13.2112 | 9.505 | 1.717 / 47.97 | element 10 |
| 18 | -49.0716 | 1 | 1.883 / 40.66 | element 11 |
| 19 | 11.5987 | 2 | air |  |
| 20 | 23.551 | 3.3277 | 1.5168 / 63.88 | element 12 |
| 21 | -10.5463 | 1 | 1.85026 / 32.35 | element 13 |
| 22 | -17.4426 | 1.5 | air |  |
| 23 | -39.5142 | 1 | 1.95 / 29.37 | element 14 |
| 24 | 14.3546 | 3.3123 | 1.6727 / 32.18 | element 15 |
| 25 | -31.7031 | 1.0351 | air |  |
| 26 | 20.4892 | 5.4304 | 1.58144 / 40.98 | element 16 |
| 27 | -9.0024 | 1 | 1.820798 / 42.71 | element 17 |
| 28 | -40.3228 | d28 | air | asphere |
| 29 | -59.5141 | 1.1354 | 1.49782 / 82.57 | element 18 |
| 30 | -26.1606 | 1 | 1.83441 / 37.28 | element 19 |
| 31 | -50.8846 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -10 | 3.41888E-05 | -2.73054E-08 | -3.06893E-09 | 3.86737E-11 | -1.6923E-13 |
| 28 | 0 | -6.20378E-05 | -2.88775E-07 | 3.11023E-09 | -4.32584E-11 | 0 |
| 31 | 0 | 2.66064E-05 | 1.04446E-07 | -5.78528E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27006 | mm | 0.0371 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.93925 | mm | 0.0558 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.67385 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 60.50093 | mm | 0.242 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.92305 | mm | 0.108 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 130.95187 | mm | 0.524 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.9397 | mm | 0.116 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
