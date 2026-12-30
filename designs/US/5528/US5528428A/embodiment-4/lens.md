# Camera lens, 7 elements, 28.9 mm, f/2.87

- lens: US5528428A/embodiment-4
- source: US5528428A
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.9
- f_number: 2.87
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Compact wide-angle objective lens". It has 7
elements with spherical surfaces only. The focal length is 28.9 mm at f/2.87, with a half field of
36.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.5 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.08 | 1.5 | 1.56384 / 60.9 | element 1 |
| 2 | 9.401 | 3.26 | air |  |
| 3 | 13.713 | 4.18 | 1.80218 / 44.7 | element 2 |
| 4 | -28.737 | 1.1 | 1.61293 / 37 | element 3 |
| 5 | 17.068 | 5 | air |  |
| 6 | 48.775 | 3.14 | 1.80218 / 44.7 | element 4 |
| 7 | -11.832 | 1 | 1.68893 / 31.1 | element 5 |
| 8 | 38.22 | 1.22 | air |  |
| 9 | -40.592 | 3.3 | 1.79668 / 45.4 | element 6 |
| 10 | -12.91 | 1.6 | air |  |
| 11 | -9.672 | 2 | 1.58144 / 40.8 | element 7 |
| 12 | -14.78 | 21.75914 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.9 | mm | 0.116 | printed | Embodiment 4 in text.md |
| f1 | focal length of the first lens (surfaces 1 and 2) |  | -37.05 | mm | 0.25 | printed | Table 4 in text.md, t_1 / f_1 = 0.088 and d2 = 3.26 |
| f5 | focal length of the last lens (surfaces 11 and 12) |  | -57.1 | mm | 1.1 | printed | Table 4 in text.md, t_4 / f_5 = 0.028 and d10 = 1.60 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 9: Table 4 prints -0.592, claim 9 prints -40.592. The printed condition value -0.030
  confirms the claim.
- Surface 12: the table and claim 9 print -13.780 and a back focal length of 20.96. Both numbers are
  those of Embodiment 3. With them the focal length is 27.23 and the condition value of the last
  lens is wrong too. With -14.780 the printed focal length and the printed condition t_4 / f_5 =
  0.028 follow. This is a correction, not a printed number; the calculated back focal length is
  21.76.
- Stop: the text puts it between the second and the third lens component.
- The table was read by an AI from the text of the patent and traced before it was taken.
