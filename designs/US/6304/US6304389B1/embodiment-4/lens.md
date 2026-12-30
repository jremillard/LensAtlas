# Zoom lens for a small sensor, 9 elements, 1 to 2.83737 mm, f/2.57 to 4.14

- lens: US6304389B1/embodiment-4
- source: US6304389B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.83737
- f_number: 2.57 to 4.14
- half_field_deg: 31.1 to 11.005
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a small image sensor, printed for a shortest focal length of 1. The front
group is negative. 9 elements, 1 aspheric surface, and a glass plate in front of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.57 | 31.1 | 2.48829 | 0.32269 | 0.306 |
| 2 | 1.45631 | 2.96 | 21.515 | 1.46045 | 0.90441 | 0.306 |
| 3 | 2.83737 | 4.14 | 11.005 | 0.36407 | 2.66504 | 0.306 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9394 | 0.1578 | 1.72916 / 54.66 | element 1 |
| 2 | 1.0611 | 0.3519 | air |  |
| 3 | -5.0841 | 0.1335 | 1.48749 / 70.24 | element 2 |
| 4 | 2.2896 | 0.0789 | air |  |
| 5 | 1.5413 | 0.2791 | 1.84666 / 23.78 | element 3 |
| 6 | 2.5303 | d6 | air |  |
| 7 | infinity | 0.1214 | air | stop |
| 8 | 4.0796 | 0.267 | 1.80400 / 46.58 | element 4 |
| 9 | -4.0796 | 0.0243 | air |  |
| 10 | 1.0805 | 0.4005 | 1.60342 / 38.02 | element 5 |
| 11 | -3.3901 | 0.4248 | 1.84666 / 23.78 | element 6 |
| 12 | 0.9223 | 0.1092 | air |  |
| 13 | 3.7115 | 0.2184 | 1.48749 / 70.24 | element 7 |
| 14 | 36.4061 | 0.625 | air |  |
| 15 | 2.5702 | 0.3883 | 1.80400 / 46.58 | element 8 |
| 16 | 34.6151 | d16 | air |  |
| 17 | 7.7356 | 0.3034 | 1.66547 / 55.18 | element 9 |
| 18 | -5.1578 | 0.1214 | air | asphere |
| 19 | infinity | 0.4053 | 1.51680 / 64.20 | filter or cover plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 1.21469E-01 | -1.82268E-01 | 4.21168E-01 | -3.89534E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 1.45631 | mm | 0.0058 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 2.83737 | mm | 0.0113 | printed | Table 4 in text.md |
| bf_1 | back focal distance | position 1 | 0.306 | mm | 0.02 | printed | Table 4 in text.md |
| bf_2 | back focal distance | position 2 | 0.306 | mm | 0.02 | printed | Table 4 in text.md |
| bf_3 | back focal distance | position 3 | 0.306 | mm | 0.02 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- The patent prints K = 1 for a sphere. That is K = 0 here.
- The head of the table prints 2.867 for the longest focal length, the lines of the variable spaces
  print 2.83737. The second number fits.
- The table was read by an AI from the text of the patent and traced before it was taken.
