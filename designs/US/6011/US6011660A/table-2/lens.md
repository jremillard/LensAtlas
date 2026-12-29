# Miniature camera lens, 2 elements, 5.51 mm, f/2

- lens: US6011660A/table-2
- source: US6011660A
- example: Table 2, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.51
- f_number: 2
- half_field_deg: 32.9
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 2
elements and 4 aspheric surfaces. The focal length is 5.51 mm at f/2, with a half field of 32.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.976 | 4.3 | 1.80831 / 46.3 | element 1, asphere |
| 2 | -7.281 | 0.6 | air | asphere |
| 3 | 4.997 | 3.8 | 1.77621 / 49.4 | element 2, asphere |
| 4 | 59.999 | 1 | air | asphere |
| 5 | infinity | 0.8 | 1.51825 / 63.8 |  |
| 6 | infinity | 4.476049 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.7436E-04 | -1.31015E-07 | -2.53846E-10 | -4.56667E-13 |
| 2 | 0 | -7.48944E-04 | -1.1921E-07 | -2.68379E-10 | -4.81835E-13 |
| 3 | 0 | -7.48762E-04 | -2.53188E-07 | -3.80999E-10 | -6.58368E-13 |
| 4 | 0 | 2.16692E-03 | -1.80991E-07 | -3.94817E-10 | -6.83533E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.51 | mm | 0.022 | printed | lens table of Table 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6 | mm | 0.051 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the first and the second lens.
