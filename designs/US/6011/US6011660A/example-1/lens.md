# Miniature camera lens, 2 elements, 4.97 mm, f/2.01

- lens: US6011660A/example-1
- source: US6011660A
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.97
- f_number: 2.01
- half_field_deg: 36.4
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 2
elements and 4 aspheric surfaces. The focal length is 4.97 mm at f/2.01, with a half field of 36.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.45 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.397 | 5 | 1.51825 / 63.8 | element 1, asphere |
| 2 | -4.264 | 0.9 | air | asphere |
| 3 | 5.773 | 4.5 | 1.80831 / 46.3 | element 2, asphere |
| 4 | 12.314 | 1 | air | asphere |
| 5 | infinity | 0.8 | 1.51825 / 63.8 |  |
| 6 | infinity | 1.453509 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.40694E-03 | 1.29383E-06 | -5.28133E-10 | -1.12011E-12 |
| 2 | 0 | 2.75436E-03 | -1.90534E-07 | -6.80485E-10 | -1.16406E-12 |
| 3 | 0 | 1.76486E-03 | -3.45557E-07 | -8.77817E-10 | -1.46513E-12 |
| 4 | 0 | 4.31567E-03 | -5.436E-07 | -9.07253E-10 | -1.49858E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.97 | mm | 0.0199 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.98 | mm | 0.0119 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the first and the second lens.
