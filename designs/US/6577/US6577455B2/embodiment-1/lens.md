# Projection television lens with field lens, 13.5 mm F/2.4, embodiment 1

- lens: US6577455B2/embodiment-1
- source: US6577455B2
- example: Preferred embodiment 1, Tables 1, 7 and 8, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.5
- f_number: 2.4
- half_field_deg: 40.6
- magnification: -0.011468
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens for a rear projection television with one small mirror chip, by Mitsubishi
Electric. The picture must be sharp and undistorted without a single aspheric surface. A field lens
close to the chip lets the lamp light in and the picture light out.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1118 from surface 1.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.55664 | 1.39602 | 1.755200/27.210 |  |
| 2 | 48.17361 | 9.819651 | air |  |
| 3 | 64.88495 | 1.225052 | 1.784720/25.760 |  |
| 4 | 46.04444 | 11.56983 | air |  |
| 5 | 85.12604 | 11.63982 | 1.784720/25.900 |  |
| 6 | -433.142 | 3.959718 | air |  |
| 7 | 74.70599 | 6.875928 | 1.612720/58.580 |  |
| 8 | 24.71763 | 14.08488 | air |  |
| 9 | -65.09552 | 1.199965 | 1.563840/60.800 |  |
| 10 | 39.22473 | 18.55041 | air |  |
| 11 | 201.802 | 10.03459 | 1.607379/56.800 |  |
| 12 | -37.31416 | 1.15046 | air |  |
| 13 | 1414.075 | 3.459921 | 1.593800/61.400 |  |
| 14 | 25.24892 | 26.55668 | air |  |
| 15 | 50.76836 | 8.201274 | 1.722500/29.200 |  |
| 16 | -296.2097 | 6.813572 | air |  |
| 17 | -49.5808 | 24.36209 | 1.568830/56.130 |  |
| 18 | -43.72033 | 7.288297 | air |  |
| 19 | -66.22138 | 6.101627 | 1.805177/25.400 |  |
| 20 | 40.37864 | 5.084779 | 1.511121/60.500 |  |
| 21 | -47.05701 | 0.3888299 | air |  |
| 22 | -150.0719 | 1.284551 | 1.612930/36.960 |  |
| 23 | -98.51202 | 1.811819 | air |  |
| 24 | 61.11409 | 18.39878 | 1.743997/44.800 | stop |
| 25 | -226.3197 | 50.00001 | air |  |
| 26 | 23.8 | 5 | 1.438750/95.000 |  |
| 27 | infinity | 4.571828 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.5 | mm | 0.054 | printed | Table 7 |
| magnification | magnification |  | -0.011468 |  | 0.0001 | printed | Table 7 |
| f_front | focal length without the field lens, surfaces 1 to 25 |  | 15.79 | mm | 0.06 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are for the green e line (546.1 nm); the indices of the table are those
  of the yellow d line.
- The table gives no distance behind the last surface; the last thickness is calculated.
- The object is the screen, 1118 mm away.
- The table was read by an AI from the text of the patent and traced before it was taken.
