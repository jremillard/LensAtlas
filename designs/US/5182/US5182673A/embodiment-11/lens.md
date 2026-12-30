# Zoom lens, 8 elements, 36.5 to 102 mm, f/2.86 to 5.9

- lens: US5182673A/embodiment-11
- source: US5182673A
- example: Embodiment 11 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.5 to 102
- f_number: 2.86 to 5.9
- half_field_deg: 31.65 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 8 elements and 2 aspheric surfaces. The focal length is 36.5 to 102 mm at f/2.86 to 5.9, with
a half field of 31.65 to 11.8 degrees. The table gives 3 positions.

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
| 1 | 36.5 | 2.86 | 31.65 | 27.651 | 7.127667 |
| 2 | 61 | not given | not given | 10.857 | 17.14708 |
| 3 | 102 | 5.9 | 11.8 | 0.8 | 33.91714 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -85.106 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 35.156 | 1.538 | air |  |
| 3 | 38.289 | 3.528 | 1.84666 / 23.83 | element 2 |
| 4 | 218.963 | d4 | air |  |
| 5 | 19.131 | 8.962 | 1.51742 / 52.15 | element 3 |
| 6 | -110.215 | 1.351 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 25.705 | 5.581 | 1.56965 / 49.39 | element 4, asphere |
| 9 | -25.12 | 0.8 | 1.84666 / 23.83 | element 5 |
| 10 | 47.428 | 3.919 | air |  |
| 11 | infinity | 11.932 | air |  |
| 12 | 56.689 | 7.728 | 1.72825 / 28.32 | element 6 |
| 13 | -14.124 | 0.8 | 1.883 / 40.8 | element 7 |
| 14 | -545.329 | 6.809 | air |  |
| 15 | -12.528 | 0.8 | 1.51728 / 69.68 | element 8, asphere |
| 16 | -35.185 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.086781 | -7.69475E-06 | -7.99035E-08 | 1.26948E-10 | -3.56775E-12 |
| 15 | -0.718346 | -2.06582E-05 | 2.53964E-08 | -7.60646E-10 | 2.96837E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5 | mm | 0.146 | printed | Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 61 | mm | 0.244 | printed | Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Embodiment 42 of the patent has the same lens elements; only the stop or the rear group moves a
  little differently.
- Surface 11 is the second diaphragm (a plane without power). The patent says that its opening stays
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
