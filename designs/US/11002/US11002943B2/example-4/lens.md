# Miniature camera lens, 7 elements, 3.97 mm, f/1.59

- lens: US11002943B2/example-4
- source: US11002943B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97
- f_number: 1.59
- half_field_deg: 39.77
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.97 mm at f/1.59, with a
half field of 39.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.77 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.944433 | 0.44936 | 1.546 / 56.114 | element 1, asphere |
| 2 | 2.977539 | 0.114456 | air | asphere |
| 3 | 2.684097 | 0.57757 | 1.546 / 56.114 | element 2, asphere |
| 4 | -14.8551 | 0.018539 | air | asphere |
| 5 | 4.307671 | 0.185386 | 1.679 / 19.236 | element 3, stop, asphere |
| 6 | 2.138972 | 0.559077 | air | asphere |
| 7 | -1112.32 | 0.276572 | 1.679 / 19.236 | element 4, asphere |
| 8 | -1112.32 | 0.195337 | air | asphere |
| 9 | 3.11964 | 0.284764 | 1.546 / 56.114 | element 5, asphere |
| 10 | 3.052659 | 0.21926 | air | asphere |
| 11 | 3.020575 | 0.350029 | 1.679 / 19.236 | element 6, asphere |
| 12 | 2.4858 | 0.130575 | air | asphere |
| 13 | 1.44499 | 0.501569 | 1.537 / 53.955 | element 7, asphere |
| 14 | 1.27 | 0.243037 | air | asphere |
| 15 | infinity | 0.11 | 1.5187 / 64.1664 |  |
| 16 | infinity | 0.596879 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.583 | 8.88E-02 | -1.19E-01 | 9.23E-02 | -9.48E-02 | 4.82E-02 | -3E-03 | -4.2E-03 |
| 2 | -20.327 | -6.6E-03 | -1.632E-01 | 1.025E-01 | 4.38E-02 | -7.22E-02 | 2.62E-02 | -5E-04 |
| 3 | -0.2671 | -4.59E-02 | -4.55E-02 | -2.7E-02 | 1.584E-01 | -3.77E-02 | -1.072E-01 | 8.26E-02 |
| 4 | 0 | 2.77E-02 | -1.403E-01 | 1.228E-01 | 1.799E-01 | -4.927E-01 | 4.448E-01 | -1.86E-01 |
| 5 | -4.5253 | -8.75E-02 | 6.31E-02 | -2.483E-01 | 8.524E-01 | -1.3993E+00 | 1.2015E+00 | -5.193E-01 |
| 6 | 0.5431 | -1.23E-01 | 1.655E-01 | -2.954E-01 | 5.449E-01 | -6.999E-01 | 5.654E-01 | -2.554E-01 |
| 7 | 0 | -2.43E-02 | -1.085E-01 | 1.778E-01 | -2.176E-01 | 2.407E-01 | -2.382E-01 | 1.432E-01 |
| 8 | 0 | -1.62E-02 | -1.425E-01 | 7.88E-02 | 9.35E-02 | -1.616E-01 | 8.85E-02 | -1.69E-02 |
| 9 | -43.017 | 1.677E-01 | -2.344E-01 | 1.196E-01 | -5.48E-02 | 3.87E-02 | -2.69E-02 | 9.4E-03 |
| 10 | -5.2037 | -3.58E-02 | 9.99E-02 | -2.203E-01 | 2.016E-01 | -1.066E-01 | 3.35E-02 | -5.7E-03 |
| 11 | -1.699 | 3.43E-02 | -2.737E-01 | 3.209E-01 | -2.494E-01 | 1.179E-01 | -3.16E-02 | 4.5E-03 |
| 12 | -0.0013 | -9.89E-02 | -4.58E-02 | 6.03E-02 | -4.08E-02 | 1.65E-02 | -3.8E-03 | 5E-04 |
| 13 | -0.8015 | -5.195E-01 | 2.893E-01 | -1.079E-01 | 3.11E-02 | -6.9E-03 | 1.1E-03 | -1E-04 |
| 14 | -1.2781 | -3.766E-01 | 2.432E-01 | -1.184E-01 | 4.16E-02 | -1E-02 | 1.6E-03 | -2E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 8E-04 | 0 |
| 2 | -1.1E-03 | 0 |
| 3 | -1.86E-02 | 0 |
| 4 | 3E-02 | 0 |
| 5 | 8.98E-02 | 0 |
| 6 | 5.41E-02 | 0 |
| 7 | -3.56E-02 | 0 |
| 8 | 0 | 0 |
| 9 | -1.2E-03 | 0 |
| 10 | 4E-04 | 0 |
| 11 | -3E-04 | 0 |
| 12 | -2E-05 | 0 |
| 13 | 7E-06 | -2E-07 |
| 14 | 9E-06 | -2E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0159 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.888 | mm | 0.0711 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.209 | mm | 0.0337 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.477 | mm | 0.0518 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16272754.8 | mm | 130000 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 517.877 | mm | 4.14 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -28.106 | mm | 0.225 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1852.192 | mm | 14.8 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.77 deg | 3.4 | mm | 0.068 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `f_element7` (calculated 13716.9): R14 printed as 1.27E+00; the element is near
  afocal, R14=1.2716 (within rounding) gives 1852.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Index: the patent does not say for which light it is. 3 of the 4 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.5187 is the glass
  with 1.51680 at the d line.
