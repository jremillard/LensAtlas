# Zoom lens, 12 elements, 24.232 to 48.463 mm, f/4.64 to 5.7

- lens: US11966030B2/example-9
- source: US11966030B2
- example: Example 9, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.232 to 48.463
- f_number: 4.64 to 5.7
- half_field_deg: 55.6 to 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 2 aspheric surfaces. The focal length is 24.232 to 48.463 mm at f/4.64 to 5.7, with a
half field of 55.6 to 30.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d19 |
|---|---|---|---|---|---|
| 1 | 24.232 | 4.64 | 55.6 | 30.183 | 1 |
| 2 | 37.772 | 4.88 | 37.9 | 11.472 | 14.213 |
| 3 | 48.463 | 5.7 | 30.2 | 4.085 | 24.646 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.62542 | 1.5 | 1.963 / 24.11 | element 1 |
| 2 | 23.94581 | 6.878 | air |  |
| 3 | 64.00404 | 1.5 | 1.72916 / 54.68 | element 2 |
| 4 | 25.10976 | 8.985 | air |  |
| 5 | -64.45664 | 0.96 | 1.48749 / 70.39 | element 3 |
| 6 | 30.30271 | 6.75 | 1.95375 / 32.32 | element 4 |
| 7 | -1849.80094 | d7 | air |  |
| 8 | 18.50187 | 7 | 1.59522 / 67.73 | element 5 |
| 9 | -52.87445 | 1 | air |  |
| 10 | -27.93008 | 2.396 | 1.5866 / 59.01 | element 6, asphere |
| 11 | -94.28961 | 1.75 | air | asphere |
| 12 | infinity | 1.674 | air | stop |
| 13 | -29.9496 | 0.85 | 1.673 / 38.26 | element 7 |
| 14 | 35.25218 | 4.06 | 1.53775 / 74.7 | element 8 |
| 15 | -15.87563 | 1.033 | air |  |
| 16 | 26.58098 | 0.85 | 1.744 / 44.79 | element 9 |
| 17 | 21.56987 | 11.132 | air |  |
| 18 | -29.48283 | 0.85 | 1.69895 / 30.13 | element 10 |
| 19 | -41.07208 | d19 | air |  |
| 20 | -165.69742 | 5.341 | 1.497 / 81.61 | element 11 |
| 21 | -33.54719 | 1.5 | 1.90525 / 35.04 | element 12 |
| 22 | -54.73449 | 23.578 | air |  |
| 23 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 24 | infinity | 1.095 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 1.4951659E-04 | -5.8044374E-06 | -1.5749888E-07 | 7.4326647E-08 | -2.2227321E-08 | 2.127656E-09 | -7.7805047E-11 |
| 11 | 0 | 2.1394243E-04 | -6.902059E-06 | 6.5613684E-07 | -9.1963584E-08 | 7.8292688E-09 | -4.7593712E-10 | -9.3255943E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.232 | mm | 0.0969 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 26.552 | mm | 0.106 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 37.772 | mm | 0.151 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 26.552 | mm | 0.106 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 48.463 | mm | 0.194 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 26.552 | mm | 0.106 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
