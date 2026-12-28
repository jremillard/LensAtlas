# Zoom lens, 9 elements, 14.489 to 40.53 mm, f/3.64 to 5.82

- lens: US9432586B2/embodiment-1
- source: US9432586B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.489 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 39.82 to 14.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 9 elements and 4 aspheric
surfaces. The focal length is 14.489 to 40.53 mm at f/3.64 to 5.82, with a half field of 39.82 to
14.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4887 | 3.64026 | 39.8216 | 22.6936 | 1.7859 | 7.0092 | 14.205514 |
| 2 | 24.2326 | 5.40784 | 24.4365 | 8.798 | 4.6296 | 11.9275 | 14.194446 |
| 3 | 40.5303 | 5.82491 | 14.7867 | 0.5 | 8.4459 | 20.1892 | 14.203328 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.8844 | 0.8 | 1.8061 / 40.7 | element 1 |
| 2 | 11.5039 | 3.4947 | air |  |
| 3 | 59.737 | 1.4 | 1.5436 / 56 | element 2, asphere |
| 4 | 21.6676 | 1.3223 | air | asphere |
| 5 | 17.8428 | 1.9878 | 1.84666 / 23.8 | element 3 |
| 6 | 35.5274 | d6 | air |  |
| 7 | 12.5873 | 2.6277 | 1.80755 / 40.9 | element 4, asphere |
| 8 | -88.8026 | 1 | air | asphere |
| 9 | infinity | 1.9458 | air | stop |
| 10 | -38.0964 | 0.5 | 1.8061 / 33.3 | element 5 |
| 11 | 8.0584 | 3.2799 | 1.48749 / 70.4 | element 6 |
| 12 | -14.2105 | 1 | air |  |
| 13 | 32.4705 | 1.5 | 1.6968 / 55.5 | element 7 |
| 14 | 997.6465 | d14 | air |  |
| 15 | -55.935 | 0.6 | 1.71736 / 29.5 | element 8 |
| 16 | 16.8376 | d16 | air |  |
| 17 | 41.5645 | 3.4077 | 1.90366 / 31.3 | element 9 |
| 18 | -103.1371 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -8.34008 | 2.26245E-05 | 1.19134E-06 | -1.88171E-08 | 9.45737E-11 |
| 4 | -0.569352 | -2.82932E-06 | 1.16528E-06 | -2.32669E-08 | 1.06535E-10 |
| 7 | -0.14089 | -2.44783E-05 | 9.07159E-07 | -3.76032E-08 | 0 |
| 8 | 3 | 2.48392E-05 | 6.51602E-07 | -3.95367E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4887 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.20554 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.8216 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.2326 | mm | 0.0969 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.19451 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 40.5303 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.20351 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
