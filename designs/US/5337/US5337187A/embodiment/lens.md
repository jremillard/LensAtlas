# Zoom lens, 13 elements, 36 to 103 mm, f/3.6 to 4.6

- lens: US5337187A/embodiment
- source: US5337187A
- example: Table 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 36 to 103
- f_number: 3.6 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 36 to 103 mm at f/3.6 to 4.6. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d12 | d19 | d25 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 2.285 | 14.399 | 3.028 | 41.122 |
| 2 | 50 | not given | 9.236 | 10.27 | 2.183 | 47.324 |
| 3 | 60 | not given | 13.128 | 8.209 | 1.779 | 50.475 |
| 4 | 70 | not given | 16.289 | 6.496 | 1.507 | 53.018 |
| 5 | 85 | not given | 19.971 | 4.295 | 1.19 | 56.186 |
| 6 | 103 | 4.6 | 23.354 | 2.011 | 1.119 | 59.138 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.125 | 1.5 | 1.86074 / 23 | element 1 |
| 2 | 58.096 | 8 | 1.5186 / 70.1 | element 2 |
| 3 | -132.377 | 0.1 | air |  |
| 4 | 33.865 | 3.8 | 1.6516 / 58.5 | element 3 |
| 5 | 57.386 | d5 | air |  |
| 6 | 52.18 | 1.5 | 1.67025 / 57.6 | element 4, asphere |
| 7 | 12.729 | 5.1 | air |  |
| 8 | -25.386 | 1.1 | 1.7481 / 52.3 | element 5 |
| 9 | 33.461 | 2.3 | 1.86074 / 23 | element 6 |
| 10 | 164.298 | 0.1 | air |  |
| 11 | 26.737 | 1.9 | 1.80458 / 25.5 | element 7 |
| 12 | 48.903 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 48.706 | 3.5 | 1.5186 / 70.1 | element 8 |
| 15 | -40.457 | 0.1 | air |  |
| 16 | 20.794 | 6.2 | 1.50137 / 58.5 | element 9 |
| 17 | -21.868 | 3 | 1.80384 / 33.9 | element 10 |
| 18 | 64.235 | 5.6 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | -2358.593 | 4.5 | 1.65844 / 50.8 | element 11 |
| 21 | -23.264 | 0.1 | air |  |
| 22 | 78.078 | 3.3 | 1.6228 / 57 | element 12 |
| 23 | -53.919 | 2.4 | air |  |
| 24 | -19.264 | 1.2 | 1.79631 / 40.9 | element 13 |
| 25 | -205.722 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.439E-06 | -6.965E-08 | 4.212E-10 | -1.669E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.122 | mm | 0.02 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 47.324 | mm | 0.02 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.475 | mm | 0.02 | printed | Table 1 in text.md |
| f_4 | focal length | position 4 | 70 | mm | 0.28 | printed | Table 1 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 53.018 | mm | 0.02 | printed | Table 1 in text.md |
| f_5 | focal length | position 5 | 85 | mm | 0.34 | printed | Table 1 in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 56.186 | mm | 0.02 | printed | Table 1 in text.md |
| f_6 | focal length | position 6 | 103 | mm | 0.412 | printed | Table 1 in text.md |
| bf_6 | paraxial focus from the last surface | position 6 | 59.138 | mm | 0.02 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- r8 is printed as 25.386 without a minus sign. Used here: -25.386. With it all six focal lengths
  and image distances are as printed.
- The second focal length is printed as 30.000. Used here: 50, as in table 2; the table gives 50.00.
- The row of surface 6 behind the table (.1000E+01, .0000, ...) is read as k = 1 (a sphere), C2 = 0
  and C4 to C10.
- Surface 19 is a second stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
