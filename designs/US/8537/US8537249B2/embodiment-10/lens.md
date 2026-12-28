# Camera lens, 14 elements, 46.351 mm, f/4.12

- lens: US8537249B2/embodiment-10
- source: US8537249B2
- example: Embodiment 10, TABLE-US-00037 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.351
- f_number: 4.12
- half_field_deg: 13.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 3 aspheric surfaces. The focal length is 46.351
mm at f/4.12, with a half field of 13.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.3999 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.5509 | 3.9755 | 1.48749 / 70.4 | element 1 |
| 2 | -519.191 | 0.15 | air |  |
| 3 | 51.782 | 1 | 1.85026 / 32.3 | element 2 |
| 4 | 34.9599 | 5 | 1.497 / 81.6 | element 3 |
| 5 | 174.2956 | 1.0928 | air |  |
| 6 | 816.5766 | 0.8 | 1.8061 / 33.3 | element 4 |
| 7 | 12.3706 | 2.0468 | 1.94595 / 18 | element 5 |
| 8 | 23.6755 | 1.3728 | air |  |
| 9 | -29.7128 | 0.7 | 1.8042 / 46.5 | element 6 |
| 10 | 963.8127 | 12.7265 | air |  |
| 11 | 17.0583 | 3.8949 | 1.73077 / 40.5 | element 7, asphere |
| 12 | 250.1186 | 1.5545 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 32.085 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 11.5461 | 3.9564 | 1.48749 / 70.4 | element 9 |
| 16 | 50.387 | 1.6 | air |  |
| 17 | 20.6014 | 5 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -19.6206 | 0.7 | 1.76182 / 26.6 | element 11 |
| 19 | -30.1835 | 4.447 | air |  |
| 20 | 34.7886 | 0.7 | 1.7725 / 49.6 | element 12 |
| 21 | 15.5636 | 18.1701 | air |  |
| 22 | -19.9073 | 0.8 | 1.8042 / 46.5 | element 13 |
| 23 | 549.0279 | 2.275 | air |  |
| 24 | 48.0291 | 3.6863 | 1.84666 / 23.8 | element 14 |
| 25 | -65.0183 | 15.051278 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.49807E-05 | -1.54639E-08 | -2.07445E-09 | -1.62546E-11 |
| 12 | 0 | -4.11674E-06 | 1.04608E-07 | -4.69379E-09 | 1.31157E-12 |
| 17 | 0 | -3.28399E-05 | 1.1361E-07 | -2.10255E-09 | 1.70015E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.3509 | mm | 0.185 | printed | TABLE-US-00037 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.05 | mm | 0.0602 | printed | TABLE-US-00037 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.3999 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
