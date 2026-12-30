# Zoom lens, 9 elements, 36 to 102.003 mm, f/2.63 to 5.82

- lens: US5182673A/embodiment-22
- source: US5182673A
- example: Embodiment 22 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102.003
- f_number: 2.63 to 5.82
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 2 aspheric surfaces. The focal length is 36 to 102.003 mm at f/2.63 to 5.82,
with a half field of 32.05 to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d17 |
|---|---|---|---|---|---|
| 1 | 36 | 2.63 | 32.05 | 27.358 | 7.088154 |
| 2 | 60.6 | not given | not given | 10.697 | 17.01637 |
| 3 | 102.003 | 5.82 | 11.75 | 0.8 | 33.73472 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80.625 | 1 | 1.835 / 42.98 | element 1 |
| 2 | 36.529 | 2.131 | air |  |
| 3 | 40.705 | 4.001 | 1.84666 / 23.83 | element 2 |
| 4 | 167.08 | d4 | air |  |
| 5 | 19.892 | 7.009 | 1.56732 / 42.84 | element 3 |
| 6 | 1438.27 | 0.8 | air |  |
| 7 | 21.525 | 4.373 | 1.5168 / 64.2 | element 4, asphere |
| 8 | -91.736 | 0.296 | air |  |
| 9 | -67.62 | 1 | 1.8503 / 32.18 | element 5 |
| 10 | 14.686 | 4.968 | 1.48749 / 70.44 | element 6 |
| 11 | -51.789 | 3.128 | air |  |
| 12 | infinity | 13.525 | air | stop |
| 13 | 11325.127 | 5.607 | 1.76182 / 26.55 | element 7 |
| 14 | -15.908 | 1 | 1.883 / 40.8 | element 8 |
| 15 | -89.201 | 5.803 | air |  |
| 16 | -12.652 | 1 | 1.4879 / 70.44 | element 9, asphere |
| 17 | -71.74 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.60524 | -8.41201E-06 | -4.54269E-08 | -6.7602E-11 | -4.71001E-14 |
| 16 | -0.430238 | 4.45948E-06 | 4.99207E-08 | -2.99869E-10 | 6.45541E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 22 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 22 in text.md |
| f_3 | focal length | position 3 | 102.003 | mm | 0.408 | printed | Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
