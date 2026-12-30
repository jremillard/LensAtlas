# Zoom lens, 8 elements, 36.502 to 102.01 mm, f/2.89 to 5.9

- lens: US5182673A/embodiment-10
- source: US5182673A
- example: Embodiment 10 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.502 to 102.01
- f_number: 2.89 to 5.9
- half_field_deg: 31.65 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 8 elements and 2 aspheric surfaces. The focal length is 36.502 to 102.01 mm at f/2.89 to 5.9,
with a half field of 31.65 to 11.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d16 |
|---|---|---|---|---|---|
| 1 | 36.502 | 2.89 | 31.65 | 29.183 | 6.967814 |
| 2 | 61.005 | not given | not given | 11.321 | 16.5701 |
| 3 | 102.01 | 5.9 | 11.8 | 0.624 | 32.64159 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -82.478 | 1.221 | 1.834 / 37.34 | element 1 |
| 2 | 28.647 | 0.871 | air |  |
| 3 | 30.543 | 4.51 | 1.84666 / 23.83 | element 2 |
| 4 | 181.54 | d4 | air |  |
| 5 | 19.466 | 7.648 | 1.51823 / 58.96 | element 3 |
| 6 | -93.61 | 1.537 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 26.409 | 4.253 | 1.54814 / 45.82 | element 4, asphere |
| 9 | -29.127 | 0.99 | 1.84666 / 23.83 | element 5 |
| 10 | 56.893 | 3.949 | air |  |
| 11 | infinity | 12.653 | air |  |
| 12 | 75.006 | 7.593 | 1.69895 / 30.05 | element 6 |
| 13 | -13.437 | 1.326 | 1.883 / 40.8 | element 7 |
| 14 | -163.24 | 6.368 | air |  |
| 15 | -11.992 | 0.944 | 1.497 / 81.61 | element 8, asphere |
| 16 | -35.711 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.068895 | -7.529721E-06 | -7.581887E-08 | 1.848291E-10 | -4.184132E-12 |
| 15 | -0.720314 | -2.032129E-05 | 3.981674E-08 | -1.029337E-09 | 3.613058E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.502 | mm | 0.146 | printed | Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 61.005 | mm | 0.244 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 102.01 | mm | 0.408 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Embodiment 41 of the patent has the same lens elements; only the stop or the rear group moves a
  little differently.
- Surface 11 is the second diaphragm (a plane without power). The patent says that its opening stays
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
