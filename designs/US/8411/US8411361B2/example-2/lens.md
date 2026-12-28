# Zoom lens, 13 elements, 5.17 to 17.249 mm, f/3.76 to 4.94

- lens: US8411361B2/example-2
- source: US8411361B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 17.249
- f_number: 3.76 to 4.94
- half_field_deg: 40.04 to 12.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, and optical apparatus and method for
forming an image of an object using the zoom lens". It has 13 elements and 5 aspheric surfaces. The
focal length is 5.17 to 17.249 mm at f/3.76 to 4.94, with a half field of 40.04 to 12.87 degrees.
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
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 3.76 | 40.04 | 0.8 | 7.4419 | 7.9695 | 4.2568 | 0.605152 |
| 2 | 11.2098 | 4.16 | 19.575 | 5.5202 | 2.7214 | 3.6539 | 8.572 | 0.607388 |
| 3 | 17.2492 | 4.94 | 12.865 | 7.0423 | 1.2 | 1.0129 | 11.2124 | 0.609021 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.9922 | 0.85 | 1.84666 / 23.78 | element 1 |
| 2 | 9.1552 | 0.97 | air |  |
| 3 | 12.3231 | 1.84 | 1.48794 / 70.23 | element 2 |
| 4 | 22.7877 | 1 | air |  |
| 5 | infinity | 7.8 | 1.834 / 37.16 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | 15.8341 | 2.43 | 1.76802 / 49.24 | element 3, asphere |
| 8 | -19.4682 | d8 | air | asphere |
| 9 | -224.1818 | 0.8 | 1.83441 / 37.28 | element 4 |
| 10 | 6.1045 | 1.17 | air | asphere |
| 11 | -9.7846 | 0.8 | 1.755 / 52.32 | element 5 |
| 12 | 9.5561 | 1.32 | 1.92286 / 18.9 | element 6 |
| 13 | -172.7064 | d13 | air |  |
| 14 | infinity | 0.2 | air | stop |
| 15 | 9.1281 | 1.43 | 1.7433 / 49.32 | element 7, asphere |
| 16 | -20.0318 | 0.2 | air |  |
| 17 | 6.9066 | 1.76 | 1.58313 / 59.37 | element 8 |
| 18 | -7.0086 | 0.8 | 1.883 / 40.76 | element 9 |
| 19 | 6.9729 | d19 | air |  |
| 20 | 12.6494 | 3 | 1.59201 / 67.02 | element 10, asphere |
| 21 | -5.7 | 0.8 | 1.84666 / 23.78 | element 11 |
| 22 | -9.4395 | d22 | air |  |
| 23 | 37.3111 | 2.17 | 1.48749 / 70.23 | element 12 |
| 24 | -6.3001 | 1.18 | 1.90366 / 31.31 | element 13 |
| 25 | -54.4048 | 1 | air |  |
| 26 | infinity | 0.6 | 1.54437 / 70.51 |  |
| 27 | infinity | 1.1 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 2.5697 | -1.8926E-04 | 2.5173E-06 | -1.4034E-07 | 2.4381E-09 |
| 8 | -9.3113 | -1.8575E-04 | 4.9028E-06 | -1.581E-07 | 2.7804E-09 |
| 10 | -10 | 5.0868E-03 | -4.3832E-04 | 3.088E-05 | -9.0219E-07 |
| 15 | -1.3576 | 1.8906E-04 | 2.766E-05 | -3.572E-06 | 2.0181E-07 |
| 20 | -0.5617 | -2.3841E-04 | 5.9719E-06 | -1.4096E-07 | 2.2681E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5977 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.04 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.2098 | mm | 0.0448 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.598 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.575 deg, position 2 | 4.05 | mm | 0.081 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.2492 | mm | 0.069 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5975 | mm | 0.00862 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.865 deg, position 3 | 4.05 | mm | 0.081 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `bf_1` (calculated 0.605152), `bf_2` (calculated 0.607388), `bf_3` (calculated
  0.609021): the printed Bf (0.5977-0.598) differs by about 0.01 from the paraxial focus of the
  printed, rounded table.
