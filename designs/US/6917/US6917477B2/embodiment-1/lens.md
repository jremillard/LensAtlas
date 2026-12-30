# Fast two-group zoom lens for day and night cameras, 2.79-13.17 mm, f/1.37, embodiment 1

- lens: US6917477B2/embodiment-1
- source: US6917477B2
- example: Embodiment 1 in text.md
- type: surveillance zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.79 to 13.17
- f_number: 1.37 to 3.13
- wavelength_um: 0.5876
- reading: AI

## Description

A surveillance zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 9
elements and 2 aspheric surfaces. The focal length is 2.79 to 13.17 mm at f/1.37 to 3.13. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d8 | d17 |
|---|---|---|---|---|
| 1 | 2.79 | 1.37 | 34.58 | 4.3 |
| 2 | 13.17 | 3.13 | 3.61 | 17.78 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.04 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 9.26 | 2.37 | air |  |
| 3 | 13.94 | 0.9 | 1.755 / 52.3 | element 2 |
| 4 | 8 | 4.78 | air |  |
| 5 | -25.39 | 0.9 | 1.71299 / 53.8 | element 3 |
| 6 | 20.12 | 0.59 | air |  |
| 7 | 17.25 | 2.64 | 1.84665 / 23.8 | element 4 |
| 8 | 1107.4 | d8 | air |  |
| 9 | 9.87 | 3.76 | 1.56867 / 58.2 | element 5, asphere |
| 10 | -27.77 | 0.1 | air | asphere |
| 11 | 19.11 | 0.8 | 1.80609 / 33.3 | element 6 |
| 12 | 7.42 | 5.12 | 1.497 / 81.5 | element 7 |
| 13 | -12.13 | 0.1 | air |  |
| 14 | 11.21 | 1.1 | 1.80517 / 25.4 | element 8 |
| 15 | 6.63 | 2 | air |  |
| 16 | infinity | 4 | 1.5168 / 64.2 | element 9 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.29736 | 3.6802E-05 | 1.064E-06 | 2.3457E-08 | -8.057E-10 |
| 10 | 0.6984 | 3.0163E-04 | 7.0767E-08 | 4.058E-08 | -1.2889E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.79 | mm | 0.0112 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.3 | mm | 0.04 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 13.17 | mm | 0.0527 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 17.78 | mm | 0.04 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K in the patent stands in 1 - K c² r²; here it is the usual conic constant, the printed number
  minus 1.
- The last glass block is the cover glass of the sensor.
- Stop: the text says that the diaphragm stands between the two lens groups. Its place is only in
  the drawing.
- The table was read by an AI from the text of the patent and traced before it was taken.
