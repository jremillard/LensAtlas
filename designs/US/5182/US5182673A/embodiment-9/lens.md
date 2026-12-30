# Zoom lens, 8 elements, 36.504 to 102.032 mm, f/2.9 to 5.9

- lens: US5182673A/embodiment-9
- source: US5182673A
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.504 to 102.032
- f_number: 2.9 to 5.9
- half_field_deg: 31.7 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 8 elements and 2 aspheric surfaces. The focal length is 36.504 to 102.032 mm at f/2.9 to 5.9,
with a half field of 31.7 to 11.75 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d17 |
|---|---|---|---|---|---|
| 1 | 36.504 | 2.9 | 31.7 | 30.402 | 7.83199 |
| 2 | 61.03 | not given | not given | 11.879 | 17.45254 |
| 3 | 102.032 | 5.9 | 11.75 | 0.8 | 33.53609 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -83.38 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 33.027 | 1.073 | air |  |
| 3 | 34.906 | 4.36 | 1.78472 / 25.7 | element 2 |
| 4 | 647.228 | d4 | air |  |
| 5 | 19.178 | 6.721 | 1.5168 / 64.2 | element 3 |
| 6 | -187.184 | 1.664 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 30.373 | 3.563 | 1.51742 / 52.15 | element 4, asphere |
| 9 | -31.353 | 0.1 | air |  |
| 10 | -32.321 | 0.8 | 1.84666 / 23.83 | element 5 |
| 11 | 152.357 | 6 | air |  |
| 12 | infinity | 11.287 | air |  |
| 13 | 276.854 | 7.042 | 1.69895 / 30.05 | element 6 |
| 14 | -11.945 | 0.8 | 1.883 / 40.8 | element 7 |
| 15 | -86.726 | 6.101 | air |  |
| 16 | -11.369 | 0.8 | 1.497 / 81.61 | element 8, asphere |
| 17 | -31.513 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.60175 | -9.92714E-06 | -8.10259E-08 | 1.17072E-10 | -2.49873E-12 |
| 16 | -0.709399 | -2.29734E-05 | -5.85055E-08 | -1.52179E-09 | 6.28546E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.504 | mm | 0.146 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 61.03 | mm | 0.244 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 102.032 | mm | 0.408 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Embodiments 46, 47 and 48 of the patent have the same lens elements; only the stop or the rear
  group moves a little differently.
- Surface 12 is the second diaphragm (a plane without power). The patent says that its opening stays
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
