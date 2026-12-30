# Zoom lens, 17 elements, 25.1 to 126.2 mm, f/4.1 to 4.3

- lens: US8238040B2/example-4
- source: US8238040B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.1 to 126.2
- f_number: 4.1 to 4.3
- half_field_deg: 42.15 to 9.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus equipped
with zoom optical system and method for manufacturing zoom optical system". It has 17 elements and 3
aspheric surfaces. The focal length is 25.1 to 126.2 mm at f/4.1 to 4.3, with a half field of 42.15
to 9.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d26 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 25.1 | 4.1 | 42.15 | 2 | 23.6 | 8.3 | 38.638243 |
| 2 | 49 | 4.3 | 23 | 20.4 | 11.7 | 2 | 55.416816 |
| 3 | 126.2 | 4.3 | 9.35 | 44.5 | 0.8 | 1.3 | 73.071403 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.0235 | 2 | 1.84666 / 23.77 | element 1 |
| 2 | 83.8012 | 7.5 | 1.59318 / 67.87 | element 2 |
| 3 | -963.4411 | 0.1 | air |  |
| 4 | 55.7667 | 6.3 | 1.755 / 52.29 | element 3 |
| 5 | 141.2394 | d5 | air |  |
| 6 | 190.7683 | 1.2 | 1.816 / 46.63 | element 4, asphere |
| 7 | 14.088 | 8 | air |  |
| 8 | -22.9439 | 1 | 1.795 / 45.3 | element 5 |
| 9 | -41.9612 | 0.1 | air |  |
| 10 | 49.9757 | 4.2 | 1.84666 / 23.77 | element 6 |
| 11 | -35.3487 | 0.5 | air |  |
| 12 | -28.1383 | 1 | 1.8061 / 40.94 | element 7 |
| 13 | 1638.3373 | d13 | air | asphere |
| 14 | infinity | 1.4 | air | stop |
| 15 | 166.9279 | 2.6 | 1.755 / 52.29 | element 8 |
| 16 | -127.4741 | 0.5 | air |  |
| 17 | 25.9521 | 1.5 | 1.84666 / 23.77 | element 9 |
| 18 | 16.604 | 7.5 | 1.48749 / 70.45 | element 10 |
| 19 | -80.1801 | 0.1 | air |  |
| 20 | 39.1993 | 3.4 | 1.59318 / 67.87 | element 11 |
| 21 | 4775.8297 | 2.5 | air |  |
| 22 | -87.5191 | 3.5 | 1.85026 / 32.35 | element 12 |
| 23 | -23.6805 | 1 | 1.755 / 52.29 | element 13 |
| 24 | 53.283 | 3 | air |  |
| 25 | -176.2204 | 1 | 1.713 / 53.89 | element 14 |
| 26 | -943.5176 | d26 | air |  |
| 27 | 739.664 | 5.7 | 1.58913 / 61.18 | element 15, asphere |
| 28 | -21.1537 | 0.1 | air |  |
| 29 | -53.7866 | 4 | 1.48749 / 70.45 | element 16 |
| 30 | -21.3293 | 2 | 1.85026 / 32.35 | element 17 |
| 31 | -73.88 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.3227E-05 | -3.1411E-08 | 4.7444E-11 | -3.4386E-14 |
| 13 | 0 | -3.0232E-06 | -1.7328E-08 | 8.5264E-12 | -8.7463E-14 |
| 27 | -31 | -1.9754E-05 | -1.5618E-08 | 4.1974E-11 | -1.1273E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.1 | mm | 0.1 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.5 | mm | 0.154 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 49 | mm | 0.196 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.4 | mm | 0.222 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 126.2 | mm | 0.505 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.8 | mm | 0.291 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
