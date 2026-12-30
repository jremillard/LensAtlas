# Camera lens, 4 elements, 1 mm, f/2.84

- lens: US6795253B2/embodiment-2
- source: US6795253B2
- example: Table 4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.84
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 1 mm at f/2.84.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- All lengths are divided by the focal length, as in the patent.
- The patent prints the conic constant as one more than the usual one. K here is the usual one.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5313 | 0.17879 | 1.755826 / 52.4 | element 1, asphere |
| 2 | 0.8994 | 0.10547 | air | asphere |
| 3 | infinity | 0.167 | air | stop |
| 4 | -0.6317 | 0.40124 | 1.614677 / 60.6 | element 2, asphere |
| 5 | -0.4395 | 0.09181 | air | asphere |
| 6 | 0.7177 | 0.19099 | 1.508692 / 56 | element 3, asphere |
| 7 | 0.5373 | 0.22354 | air | asphere |
| 8 | infinity | 0.11177 | 1.516329 / 64.1 | element 4 |
| 9 | infinity | 0.09190498 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.437886 | -5.096744E-02 | -3.672974E+00 | 1.290241E+02 | -5.328737E+02 |
| 2 | 1.712599 | 2.265553E+00 | 2.543207E+01 | 3.400884E+02 | 6.703048E+02 |
| 4 | -12.679 | -6.86553E+00 | 3.071079E+01 | -6.585477E+01 | 9.115346E+02 |
| 5 | -0.128008 | 2.298116E-01 | 3.109354E+01 | -3.117176E+02 | 1.225756E+03 |
| 6 | -10.30079 | 3.021589E+00 | -2.106266E+01 | 6.282047E+01 | -6.614596E+01 |
| 7 | -0.661179 | -2.092383E-01 | -1.328609E+01 | 4.455271E+01 | -5.151744E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length calculated from the table is 1.004 and not 1.000, as if the indices belonged to a
  slightly shorter wavelength.
- The printed image distance is 0.10701. It is the best focus and lies 0.0151 behind the paraxial
  focus that stands in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
