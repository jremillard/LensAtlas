# Zoom lens, 9 elements, 14.489 to 40.534 mm, f/3.64 to 5.82

- lens: US9432586B2/embodiment-3
- source: US9432586B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.489 to 40.534
- f_number: 3.64 to 5.82
- half_field_deg: 39.94 to 14.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 9 elements and 4 aspheric
surfaces. The focal length is 14.489 to 40.534 mm at f/3.64 to 5.82, with a half field of 39.94 to
14.65 degrees. The table gives 3 positions.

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
| 1 | 14.4893 | 3.64015 | 39.9399 | 20.7097 | 1.7859 | 7.848 | 14.201314 |
| 2 | 24.234 | 5.20101 | 24.1939 | 8.6891 | 4.334 | 13.8209 | 14.200727 |
| 3 | 40.5336 | 5.82495 | 14.6533 | 0.82 | 8.4459 | 21.028 | 14.202431 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.3154 | 0.8 | 1.8045 / 39.6 | element 1 |
| 2 | 11.9066 | 3.2994 | air |  |
| 3 | -330.8239 | 0.6 | 1.51633 / 64.1 | element 2 |
| 4 | 30.5151 | 1 | air | asphere |
| 5 | 23.3189 | 2.0104 | 1.84666 / 23.8 | element 3 |
| 6 | 106.6222 | d6 | air |  |
| 7 | 11.8824 | 2.2586 | 1.80998 / 40.9 | element 4, asphere |
| 8 | -99.769 | 1.0225 | air | asphere |
| 9 | infinity | 2.1283 | air | stop |
| 10 | -26.2812 | 0.5 | 1.8061 / 33.3 | element 5 |
| 11 | 7.9 | 2.7748 | 1.48749 / 70.4 | element 6 |
| 12 | -16.1717 | 1 | air |  |
| 13 | 24.4337 | 1.5 | 1.618 / 63.4 | element 7 |
| 14 | -75.8574 | d14 | air |  |
| 15 | -251.3082 | 0.5 | 1.68893 / 31.1 | element 8 |
| 16 | 14.4688 | d16 | air | asphere |
| 17 | 127.5522 | 3.1207 | 1.76182 / 26.6 | element 9 |
| 18 | -38.1335 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.09917E-05 | -1.37384E-08 | -2.72166E-09 | 2.63537E-12 |
| 7 | 0 | -9.44317E-06 | 5.32721E-07 | -2.84708E-08 | 5.948E-10 |
| 8 | 0 | 3.89006E-05 | 3.65226E-07 | -3.27918E-08 | 7.05471E-10 |
| 16 | 0 | 3.94023E-05 | -9.77024E-07 | 3.15441E-08 | -8.42007E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4893 | mm | 0.058 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.20156 | mm | 0.0568 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.9399 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 24.234 | mm | 0.0969 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.20116 | mm | 0.0568 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 40.5336 | mm | 0.162 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.20327 | mm | 0.0568 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
