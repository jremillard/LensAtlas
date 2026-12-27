# Zoom lens, 22 elements, 45 to 131 mm, f/2.3

- lens: US12742952B2/example-5
- source: US12742952B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45 to 131
- f_number: 2.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
22 elements and one aspheric surface. The focal length is 45 to 131 mm at f/2.3. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 45 | 2.3 | not given | 4.23 | 40.95 | 3.42 | 19.58 |
| 2 | 85 | 2.3 | not given | 40.23 | 7.56 | 10.41 | 9.98 |
| 3 | 131 | 2.3 | not given | 59.21 | 4.59 | 2.88 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.08 | 1.58313 / 59.4 | element 1 |
| 2 | -252.578 | 0.2 | air |  |
| 3 | -1373.552 | 2.9 | 1.64 / 60.1 | element 2 |
| 4 | 134.783 | 27.92 | air |  |
| 5 | -122.271 | 2.3 | 1.64 / 60.1 | element 3 |
| 6 | 122.968 | 4.78 | 1.84666 / 23.8 | element 4 |
| 7 | 301.282 | 3.89 | air |  |
| 8 | 475.195 | 8.59 | 1.497 / 81.5 | element 5 |
| 9 | -117.444 | 0.3 | air |  |
| 10 | 185.531 | 2.3 | 1.84666 / 23.8 | element 6 |
| 11 | 82.989 | 12.19 | 1.497 / 81.5 | element 7 |
| 12 | -213.462 | 0.2 | air |  |
| 13 | 78.1 | 8.49 | 1.72916 / 54.7 | element 8 |
| 14 | 352.078 | d14 | air |  |
| 15 | 767.929 | 1.3 | 1.53775 / 74.7 | element 9 |
| 16 | 42.423 | 4.77 | air |  |
| 17 | -526.368 | 1.2 | 1.6134 / 44.3 | element 10 |
| 18 | 47.303 | 3.84 | 1.84666 / 23.8 | element 11 |
| 19 | 132.805 | 4.98 | air |  |
| 20 | -58.327 | 1.3 | 1.6968 / 55.5 | element 12 |
| 21 | -210.627 | d21 | air |  |
| 22 | -75.234 | 1.4 | 1.43875 / 94.7 | element 13 |
| 23 | 842.023 | d23 | air |  |
| 24 | infinity | 3.77 | air | stop |
| 25 | 74.284 | 5.74 | 1.90525 / 35 | element 14 |
| 26 | -485.693 | d26 | air | asphere |
| 27 | 55.529 | 7.18 | 1.72916 / 54.7 | element 15 |
| 28 | -807.003 | 0.67 | air |  |
| 29 | 119.77 | 2 | 1.85478 / 24.8 | element 16 |
| 30 | 30.269 | 12.09 | 1.43875 / 94.7 | element 17 |
| 31 | -137.18 | 6.24 | air |  |
| 32 | 386.578 | 9.05 | 1.60311 / 60.6 | element 18 |
| 33 | -36.786 | 1.5 | 1.85025 / 30.1 | element 19 |
| 34 | -146.068 | 0.56 | air |  |
| 35 | 100.272 | 9.04 | 1.89286 / 20.4 | element 20 |
| 36 | -34.502 | 1.4 | 1.85025 / 30.1 | element 21 |
| 37 | 41.026 | 8.3 | air |  |
| 38 | 107.432 | 2.58 | 1.83481 / 42.7 | element 22 |
| 39 | 2158.27 | 20 | air |  |
| 40 | infinity | 2.8 | 1.51633 / 64.1 |  |
| 41 | infinity | 30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 26 | -1 | 1.31931E-06 | -1.58495E-11 | -3.48044E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45 | mm | 0.18 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 51.84 | mm | 0.207 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 85 | mm | 0.34 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 51.84 | mm | 0.207 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 51.84 | mm | 0.207 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
