# Fast two-group zoom lens for day and night cameras, 2.56-12.08 mm, f/1.36, embodiment 4

- lens: US6917477B2/embodiment-4
- source: US6917477B2
- example: Embodiment 4 in text.md
- type: surveillance zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.56 to 12.08
- f_number: 1.36 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A surveillance zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 9
elements and 2 aspheric surfaces. The focal length is 2.56 to 12.08 mm at f/1.36 to 3.1. The table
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
| 1 | 2.56 | 1.36 | 32.9 | 4.21 |
| 2 | 12.08 | 3.1 | 4.24 | 18.43 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.27 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 8.57 | 4.4 | air |  |
| 3 | 18.14 | 0.9 | 1.755 / 52.3 | element 2 |
| 4 | 7.53 | 4.12 | air |  |
| 5 | -24.55 | 0.9 | 1.71299 / 53.8 | element 3 |
| 6 | 18.63 | 0.58 | air |  |
| 7 | 15.89 | 2.44 | 1.84665 / 23.8 | element 4 |
| 8 | 339.19 | d8 | air |  |
| 9 | 10.06 | 3.76 | 1.56867 / 58.2 | element 5, asphere |
| 10 | -30.75 | 0.1 | air | asphere |
| 11 | 18.32 | 0.8 | 1.80609 / 33.3 | element 6 |
| 12 | 7.15 | 5.5 | 1.497 / 81.5 | element 7 |
| 13 | -12.18 | 0.1 | air |  |
| 14 | 11.25 | 1.29 | 1.80517 / 25.4 | element 8 |
| 15 | 6.93 | 2 | air |  |
| 16 | infinity | 4 | 1.5168 / 64.2 | element 9 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.2471 | 4.1001E-05 | 1.0856E-06 | 2.2189E-08 | -8.0602E-10 |
| 10 | 0.7027 | 2.8103E-04 | 1.5442E-07 | 3.9607E-08 | -1.3615E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.56 | mm | 0.0102 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.21 | mm | 0.04 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 12.08 | mm | 0.0483 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 18.43 | mm | 0.04 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K in the patent stands in 1 - K c² r²; here it is the usual conic constant, the printed number
  minus 1.
- The last glass block is the cover glass of the sensor.
- Stop: the text says that the diaphragm stands between the two lens groups. Its place is only in
  the drawing.
- The table was read by an AI from the text of the patent and traced before it was taken.
