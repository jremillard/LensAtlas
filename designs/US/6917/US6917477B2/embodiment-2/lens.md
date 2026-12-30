# Fast two-group zoom lens for day and night cameras, 2.89-13.71 mm, f/1.38, embodiment 2

- lens: US6917477B2/embodiment-2
- source: US6917477B2
- example: Embodiment 2 in text.md
- type: surveillance zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.89 to 13.71
- f_number: 1.38 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A surveillance zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 9
elements and 2 aspheric surfaces. The focal length is 2.89 to 13.71 mm at f/1.38 to 3.1. The table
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
| 1 | 2.89 | 1.38 | 35.54 | 4.6 |
| 2 | 13.71 | 3.1 | 3.48 | 18.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.31 | 1 | 1.816 / 46.6 | element 1 |
| 2 | 10.85 | 1.87 | air |  |
| 3 | 17.21 | 0.9 | 1.8348 / 42.7 | element 2 |
| 4 | 7.82 | 4.65 | air |  |
| 5 | -22.36 | 0.9 | 1.71299 / 53.8 | element 3 |
| 6 | 42.97 | 0.1 | air |  |
| 7 | 19.1 | 2.55 | 1.84665 / 23.8 | element 4 |
| 8 | -646.83 | d8 | air |  |
| 9 | 10.72 | 3.76 | 1.56867 / 58.2 | element 5, asphere |
| 10 | -44.54 | 0.1 | air | asphere |
| 11 | 19.59 | 0.8 | 1.84665 / 23.8 | element 6 |
| 12 | 9.18 | 4.76 | 1.56907 / 71.3 | element 7 |
| 13 | -14.66 | 0.1 | air |  |
| 14 | 10.26 | 0.8 | 1.60562 / 43.7 | element 8 |
| 15 | 6 | 2 | air |  |
| 16 | infinity | 5 | 1.5168 / 64.2 | element 9 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.5733 | 1.9034E-05 | 2.3758E-08 | 7.2354E-09 | -4.5433E-10 |
| 10 | 0.7161 | 2.2112E-04 | -1.2411E-06 | 5.0344E-08 | -1.0831E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.89 | mm | 0.0116 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.6 | mm | 0.04 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 13.71 | mm | 0.0548 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 18.3 | mm | 0.04 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K in the patent stands in 1 - K c² r²; here it is the usual conic constant, the printed number
  minus 1.
- The last glass block is the cover glass of the sensor.
- Stop: the text says that the diaphragm stands between the two lens groups. Its place is only in
  the drawing.
- The table was read by an AI from the text of the patent and traced before it was taken.
