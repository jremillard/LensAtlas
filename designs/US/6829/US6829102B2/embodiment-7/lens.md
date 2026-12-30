# Zoom lens, 8 elements, 5.97 to 16.87 mm, f/2.62 to 4.51

- lens: US6829102B2/embodiment-7
- source: US6829102B2
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.87
- f_number: 2.62 to 4.51
- half_field_deg: 39.24 to 15.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, and camera and portable information
terminal for utilizing zoom lens". It has 8 elements and 5 aspheric surfaces. The focal length is
5.97 to 16.87 mm at f/2.62 to 4.51, with a half field of 39.24 to 15.54 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.62 | 39.24 | 18.875 | 1.887 | 5.175 | 0.9853378 |
| 2 | 10.04 | not given | not given | 7.31 | 7.14 | 5.375 | 0.9981673 |
| 3 | 16.87 | 4.51 | 15.54 | 1.5 | 18.785 | 2.84 | 0.9940657 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.561 | 1.2 | 1.7725 / 49.5 | element 1 |
| 2 | 9.2 | 2.09 | air |  |
| 3 | 20.981 | 1.32 | 1.7433 / 49.3 | element 2 |
| 4 | 7.274 | 2.96 | air | asphere |
| 5 | 15.044 | 2.6 | 1.7174 / 29.5 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 8.93 | 1.75 | 1.7433 / 49.33 | element 4, asphere |
| 9 | 33.417 | 1.9 | air |  |
| 10 | 12.84 | 2.53 | 1.8467 / 23.8 | element 5 |
| 11 | 5 | 2.99 | 1.4876 / 70.4 | element 6 |
| 12 | 13.447 | 0.33 | air |  |
| 13 | 61.659 | 1.42 | 1.5891 / 61.3 | element 7 |
| 14 | -24.532 | d14 | air | asphere |
| 15 | 20.245 | 1.75 | 1.5891 / 61.3 | element 8, asphere |
| 16 | 210.323 | d16 | air | asphere |
| 17 | infinity | 3.33 | 1.5168 / 64.2 | filter or cover plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.75046E-04 | -7.37622E-06 | 4.22576E-07 | -2.60845E-08 | 5.93641E-10 | -1.22582E-12 | -1.85556E-13 | 2.14071E-15 |
| 8 | 0 | -9.10992E-05 | -2.61147E-07 | -3.73517E-08 | 7.83826E-10 | 0 | 0 | 0 | 0 |
| 14 | 0 | 2.03369E-04 | -5.82413E-07 | 5.4079E-07 | -2.24755E-08 | 0 | 0 | 0 | 0 |
| 15 | 0 | 2.06221E-05 | -4.65805E-06 | 9.96942E-08 | 1.77863E-09 | 0 | 0 | 0 | 0 |
| 16 | 0 | 4.49165E-05 | -8.99826E-06 | 2.28409E-07 | 7.3749E-10 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 10.04 | mm | 0.0402 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 16.87 | mm | 0.0675 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the text prints A6 of surface 4 as -0.737622E-6 and A10 of surface 8 as 0.783826E-8.
  With -0.737622E-5 and 0.783826E-9, the sizes of the other embodiments, the light meets in one
  point.
- The table prints 1.600 for space A at the long focal length. With 1.5, the number of most other
  embodiments, the focal length 16.87 comes out as printed and the image stays in one place; 1.6
  gives 16.78.
- The text also lists aspheric terms for surface 16, which has no mark in the table. They are used
  as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
