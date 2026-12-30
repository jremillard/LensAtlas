# Camera lens, 4 elements, 35.7 to 68.6 mm, f/4.99 to 9.58

- lens: US5991094A/embodiment-6
- source: US5991094A
- example: TABLE 7 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.7 to 68.6
- f_number: 4.99 to 9.58
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Zoom lens system for a lens shutter camera". It
has 4 elements and 2 aspheric surfaces. The focal length is 35.7 to 68.6 mm at f/4.99 to 9.58. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 35.7 | 4.99 | 9.204 | 11.2836 |
| 2 | 46 | 6.42 | 5.751 | 21.68837 |
| 3 | 68.6 | 9.58 | 2 | 42.9035 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.377 | 1.6 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 12.367 | 6 | air |  |
| 3 | 57.013 | 3 | 1.4931 / 83.58 | element 2 |
| 4 | -11.228 | 2.051 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -22.653 | 3 | 1.5834 / 30.23 | element 3, asphere |
| 7 | -16.648 | 3.953 | air |  |
| 8 | -8.309 | 1 | 1.744 / 44.9 | element 4 |
| 9 | -21.354 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.573E-04 | -4.9544E-07 | -4.029E-08 | 1.8305E-10 | 2.0862E-12 |
| 6 | 0 | 1.4685E-04 | -2.381E-06 | 1.5384E-07 | -2.7695E-09 | 2.1005E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.7 | mm | 0.06 | printed | TABLE 7 in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.06 | printed | TABLE 7 in text.md |
| f_3 | focal length | position 3 | 68.6 | mm | 0.06 | printed | TABLE 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic value ε is printed as 0.10000 x 10, which is 1: a plain sphere plus the printed terms.
- The longest focal length is printed as 68.6. The table gives 67.0.
- The second list of aspheric terms is headed r8, but surface 8 is not marked as aspheric. The list
  belongs to surface 6, which is marked.
- The table was read by an AI from the text of the patent and traced before it was taken.
