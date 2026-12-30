# Fast two-group zoom lens for day and night cameras, 2.83-13.38 mm, f/1.36, embodiment 3

- lens: US6917477B2/embodiment-3
- source: US6917477B2
- example: Embodiment 3 in text.md
- type: surveillance zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.83 to 13.38
- f_number: 1.36 to 3.07
- wavelength_um: 0.5876
- reading: AI

## Description

A surveillance zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 9
elements and 2 aspheric surfaces. The focal length is 2.83 to 13.38 mm at f/1.36 to 3.07. The table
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
| 1 | 2.83 | 1.36 | 34.37 | 3.6 |
| 2 | 13.38 | 3.07 | 3.64 | 17.09 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.57 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 9.5 | 1.96 | air |  |
| 3 | 12.76 | 0.9 | 1.78589 / 44.2 | element 2 |
| 4 | 7.73 | 4.88 | air |  |
| 5 | -26.56 | 0.9 | 1.7725 / 49.6 | element 3 |
| 6 | 24.56 | 0.36 | air |  |
| 7 | 17.36 | 2.59 | 1.84665 / 23.8 | element 4 |
| 8 | 427.9 | d8 | air |  |
| 9 | 10.26 | 3.76 | 1.56872 / 58.2 | element 5, asphere |
| 10 | -30.07 | 0.1 | air | asphere |
| 11 | 18.31 | 0.8 | 1.80609 / 33.3 | element 6 |
| 12 | 6.57 | 5.81 | 1.56907 / 71.3 | element 7 |
| 13 | -14.34 | 0.1 | air |  |
| 14 | 11.63 | 0.8 | 1.80609 / 33.3 | element 8 |
| 15 | 6.93 | 2 | air |  |
| 16 | infinity | 5 | 1.5168 / 64.2 | element 9 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.22504 | 8.3148E-05 | 2.4138E-07 | 1.089E-08 | -3.0507E-10 |
| 10 | 0.7079 | 3.1979E-04 | -1.7342E-06 | 5.0208E-08 | -1.0097E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.83 | mm | 0.0113 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 3.6 | mm | 0.04 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 13.38 | mm | 0.0535 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 17.09 | mm | 0.04 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K in the patent stands in 1 - K c² r²; here it is the usual conic constant, the printed number
  minus 1.
- The last glass block is the cover glass of the sensor.
- Stop: the text says that the diaphragm stands between the two lens groups. Its place is only in
  the drawing.
- The table was read by an AI from the text of the patent and traced before it was taken.
