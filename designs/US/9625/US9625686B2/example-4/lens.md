# Zoom lens, 15 elements, 10.3 to 97.01 mm, f/3.5 to 5.6

- lens: US9625686B2/example-4
- source: US9625686B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 97.01
- f_number: 3.5 to 5.6
- half_field_deg: 39.85 to 4.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
method for manufacturing zooming optical system". It has 15 elements and 2 aspheric surfaces. The
focal length is 10.3 to 97.01 mm at f/3.5 to 5.6, with a half field of 39.85 to 4.68 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.5 | 39.855 | 2.328 | 19.446 | 6.199 | 14.183067 |
| 2 | 50 | 5.2 | 8.95 | 33.549 | 5.642 | 3.5 | 36.029723 |
| 3 | 97.01 | 5.6 | 4.685 | 45.003 | 2.4 | 3.615 | 42.682452 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.035 | 1.6 | 1.995973 / 28.75 | element 1 |
| 2 | 56.255 | 5.824 | 1.49782 / 82.51 | element 2 |
| 3 | -238.373 | 0.1 | air |  |
| 4 | 50.086 | 4.577 | 1.772927 / 50.05 | element 3 |
| 5 | 242.611 | d5 | air |  |
| 6 | 57.243 | 1.2 | 1.878662 / 37.67 | element 4, asphere |
| 7 | 8.942 | 3.645 | air |  |
| 8 | -17.572 | 1.2 | 1.882997 / 40.76 | element 5 |
| 9 | 43.025 | 0.1 | air |  |
| 10 | 20.98 | 3.779 | 1.810399 / 22.65 | element 6 |
| 11 | -15.077 | 0.58 | air |  |
| 12 | -11.668 | 1.2 | 1.882997 / 40.76 | element 7 |
| 13 | -30.843 | d13 | air |  |
| 14 | 22.438 | 2.768 | 1.75491 / 52.33 | element 8 |
| 15 | -41.025 | 0.5 | air |  |
| 16 | infinity | 1.6 | air | stop |
| 17 | 14.301 | 3.206 | 1.49782 / 82.51 | element 9 |
| 18 | -21.553 | 1.2 | 1.970527 / 23.71 | element 10 |
| 19 | 96.06 | 2.155 | air |  |
| 20 | -149.641 | 1.2 | 1.882794 / 40.61 | element 11 |
| 21 | 10.106 | 2.398 | 2.0023 / 28.33 | element 12 |
| 22 | 24.619 | d22 | air |  |
| 23 | 20.677 | 3.184 | 1.59319 / 67.9 | element 13, asphere |
| 24 | -23.793 | 0.1 | air |  |
| 25 | 610.6 | 3.859 | 1.605665 / 39.91 | element 14 |
| 26 | -8.915 | 1.2 | 1.890148 / 39.59 | element 15 |
| 27 | -90.902 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.55E-05 | -9.41E-08 | 2.04E-09 | -1.22E-12 |
| 23 | 0 | -4.75E-05 | 3.47E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.18 | mm | 0.0567 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.855 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.03 | mm | 0.144 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 97.01 | mm | 0.388 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.68 | mm | 0.171 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
