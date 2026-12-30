# Wide-angle lens, 5 elements, 9 mm, f/4.1

- lens: US6825993B2/embodiment-2
- source: US6825993B2
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: 4.11
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens having aspheric
surface". It has 5 elements and 3 aspheric surfaces. The focal length is 9 mm at f/4.11, with a half
field of 30.8 degrees.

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
- Half field: 30.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.163 | 1.5 | 1.5114 / 52.3 | element 1, asphere |
| 2 | 4.2 | 5.71 | air |  |
| 3 | 5 | 2.5 | 1.5114 / 52.3 | element 2, asphere |
| 4 | 5.871 | 1.83 | air |  |
| 5 | infinity | 1.87 | air | stop |
| 6 | 8.596 | 4.77 | 1.77621 / 49.6 | element 3 |
| 7 | -5.205 | 1.4 | 1.81264 / 25.4 | element 4 |
| 8 | -38.184 | 0.1 | air |  |
| 9 | 8.81 | 1.5 | 1.5114 / 52.3 | element 5, asphere |
| 10 | 8.918 | 8.355793 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.86E-04 | 5.386E-07 | 1.369E-07 |
| 3 | 0 | -1.341E-04 | -2.486E-05 | 3.926E-06 |
| 9 | 0 | -1.158E-03 | 1.107E-06 | -1.023E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | Embodiment 2 in text.md |
| f_front | focal length of elements 1 and 2 together |  | -25.01 | mm | 0.2 | printed | Table 6 in text.md, f_1-2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts K as 1 for a sphere; here K = 0.
- The printed distance to the picture is 8.85 mm, the calculated one 8.36 mm. In embodiment 1 both
  agree. The difference is that of a cover glass of about 1.4 mm, but the patent does not say so;
  the focal lengths of the lens and of its front follow from the table to four digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
