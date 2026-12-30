# Zoom lens, 15 elements, 9 to 71.9 mm, f/2

- lens: US5627682A/embodiment-3
- source: US5627682A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 71.9
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements and
3 aspheric surfaces. The focal length is 9 to 71.9 mm at f/2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d13 | d16 | d28 |
|---|---|---|---|---|---|---|
| 1 | 9 | 2 | 1.4 | 16.3007 | 22.4529 | 13.92017 |
| 2 | 24 | not given | 18.3336 | 3.1548 | 18.6652 | 13.92016 |
| 3 | 71.9 | not given | 26.4559 | 12.6977 | 1 | 13.92003 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 403.4986 | 2.1 | 1.84666 / 23.88 | element 1 |
| 2 | 83.8074 | 5.82 | 1.618 / 63.38 | element 2 |
| 3 | -232.5669 | 0.1 | air |  |
| 4 | 63.3505 | 4.1 | 1.497 / 81.61 | element 3 |
| 5 | -1692.5589 | 0.1 | air |  |
| 6 | 35.0932 | 4.8 | 1.497 / 81.61 | element 4 |
| 7 | 107.9306 | d7 | air |  |
| 8 | -373.0576 | 1.2 | 1.72916 / 54.68 | element 5 |
| 9 | 12.7013 | 4.7751 | air |  |
| 10 | -44.6535 | 1.2 | 1.741 / 52.68 | element 6 |
| 11 | 66.8377 | 0.1 | air |  |
| 12 | 23.8103 | 2.3 | 1.80518 / 25.43 | element 7 |
| 13 | -240.8486 | d13 | air |  |
| 14 | -45.4237 | 1.2 | 1.72916 / 54.68 | element 8, asphere |
| 15 | 26.0782 | 1.6 | 1.7552 / 27.51 | element 9 |
| 16 | 56.5259 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 16.1803 | 2.8 | 1.618 / 63.38 | element 10, asphere |
| 19 | -329.1617 | 0.1 | air |  |
| 20 | 14.0395 | 4.177 | 1.6516 / 58.52 | element 11 |
| 21 | 39.1906 | 0.8 | 1.68893 / 31.08 | element 12 |
| 22 | 13.6452 | 0.5176 | air |  |
| 23 | 15.3523 | 3.9381 | 1.6516 / 58.52 | element 13 |
| 24 | 308.9664 | 0.3994 | air |  |
| 25 | -44.3779 | 1.004 | 1.7847 / 26.22 | element 14 |
| 26 | 12.1916 | 2.5836 | air | asphere |
| 27 | 40.6779 | 1.8 | 1.744 / 44.73 | element 15 |
| 28 | -20.4704 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 8.3612E-06 | 1.3128E-08 |
| 18 | 0 | -1.8313E-05 | -4.5662E-08 |
| 26 | 0 | 1.701E-04 | 7.5527E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 71.9 | mm | 0.288 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of the lens between surfaces 14 and 15 is 1.72916, the patent text
  has 1.7916. The Abbe number 54.68 belongs to 1.72916, and with it all three focal lengths of the
  table of spaces follow and the image stays at one place.
- The head of the example gives the longest focal length as 74.9, the table of spaces as 71.9. The
  lens has 71.9.
- The table was read by an AI from the text of the patent and traced before it was taken.
