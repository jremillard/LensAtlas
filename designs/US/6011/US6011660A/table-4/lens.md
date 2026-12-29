# Camera lens, 2 elements, 5.01 mm, f/2.17

- lens: US6011660A/table-4
- source: US6011660A
- example: Table 4, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.01
- f_number: 2.17
- half_field_deg: 36.4
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 2 elements and
one aspheric surface. The focal length is 5.01 mm at f/2.17, with a half field of 36.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.08 | 4.4 | 1.80831 / 46.3 | element 1 |
| 2 | -5.473 | 0.1 | air |  |
| 3 | 3.903 | 3.3 | 1.49217 / 57.3 | element 2 |
| 4 | 71.43 | 1 | air | asphere |
| 5 | infinity | 0.8 | 1.51825 / 63.8 |  |
| 6 | infinity | 3.570484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 4.72286E-03 | 5.2485E-07 | 9.75245E-10 | 1.78605E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.01 | mm | 0.02 | printed | lens table of Table 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.08 | mm | 0.0203 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the first and the second lens.
