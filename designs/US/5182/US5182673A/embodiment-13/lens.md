# Zoom lens, 8 elements, 36.502 to 102.011 mm, f/2.88 to 5.9

- lens: US5182673A/embodiment-13
- source: US5182673A
- example: Embodiment 13 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.502 to 102.011
- f_number: 2.88 to 5.9
- half_field_deg: 31.85 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 8 elements and 2 aspheric surfaces. The focal length is 36.502 to 102.011 mm at f/2.88 to
5.9, with a half field of 31.85 to 11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 |
|---|---|---|---|---|---|
| 1 | 36.502 | 2.88 | 31.85 | 28.79 | 7.139002 |
| 2 | 61.005 | not given | not given | 11.283 | 17.35669 |
| 3 | 102.011 | 5.9 | 11.8 | 0.8 | 34.45399 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -85.106 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 31.315 | 1.255 | air |  |
| 3 | 33.719 | 4.06 | 1.80518 / 25.46 | element 2 |
| 4 | 330.722 | d4 | air |  |
| 5 | 16.825 | 6.246 | 1.51728 / 69.68 | element 3 |
| 6 | -57.088 | 0.8 | 1.84666 / 23.83 | element 4 |
| 7 | -157.964 | 2.681 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 27.315 | 11.821 | 1.48749 / 70.44 | element 5, asphere |
| 10 | -15.057 | 0.1 | air |  |
| 11 | -14.726 | 0.8 | 1.883 / 40.8 | element 6 |
| 12 | 108.732 | 11.787 | air |  |
| 13 | 88.523 | 2.853 | 1.80518 / 25.46 | element 7 |
| 14 | -82.355 | 9.407 | air |  |
| 15 | -12.998 | 0.8 | 1.497 / 81.61 | element 8, asphere |
| 16 | -66.676 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.911422 | -1.1451E-05 | -1.2433E-07 | 3.36576E-10 | -8.57986E-12 |
| 15 | -0.667695 | -1.40886E-05 | -1.98246E-08 | -1.12206E-10 | 3.42305E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.502 | mm | 0.146 | printed | Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 61.005 | mm | 0.244 | printed | Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 102.011 | mm | 0.408 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
