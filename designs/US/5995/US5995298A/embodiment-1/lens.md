# Zoom lens, 3 elements, 29.84 to 54.139 mm, f/5.75 to 10.43

- lens: US5995298A/embodiment-1
- source: US5995298A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.84 to 54.139
- f_number: 5.75 to 10.43
- half_field_deg: 35.95 to 21.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 3 elements and 2
aspheric surfaces. The focal length is 29.84 to 54.139 mm at f/5.75 to 10.43, with a half field of
35.95 to 21.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.9 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 29.84 | 5.75 | 35.95 | 14.878 | 9.75639 |
| 2 | 38.368 | 7.39 | 29.4 | 11.465 | 19.534294 |
| 3 | 54.139 | 10.43 | 21.8 | 7.986 | 37.617302 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.716 | 1.95 | 1.58364 / 30.3 | element 1, asphere |
| 2 | -333.515 | 0.97 | air |  |
| 3 | 65.557 | 3.53 | 1.49023 / 57.6 | element 2, asphere |
| 4 | -7.544 | d4 | air |  |
| 5 | -11.676 | 2.38 | 1.49023 / 57.6 | element 3 |
| 6 | 318.791 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 13.692 | -2.1027E-04 | 1.3823E-09 | -4.007E-15 | -1.1121E-19 |
| 3 | -0.10165 | -5.1857E-06 | 1.314E-08 | 8.8089E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.84 | mm | 0.119 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 38.368 | mm | 0.153 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 54.139 | mm | 0.217 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.756 | mm | 0.05 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.617 | mm | 0.15 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Table 3 prints 19.368 mm for the back focus of the middle position. The table gives 19.534 mm
  there, although all three focal lengths and the other two back focuses fit to the last digit. It
  is a misprint.
- Table 2 prints the curvature of surface 1 without its minus sign.
