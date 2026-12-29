# Camera lens, 5 elements, 9.1 mm, f/4.11

- lens: US6825993B2/table-1
- source: US6825993B2
- example: Table 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.1
- f_number: 4.11
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens having aspheric
surface". It has 5 elements and 3 aspheric surfaces. The focal length is 9.1 mm at f/4.11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.94 | 2.76 | 1.5114 / 52.3 | element 1, asphere |
| 2 | 4.3 | 6.56 | air |  |
| 3 | 3.911 | 2.54 | 1.5114 / 52.3 | element 2, asphere |
| 4 | 3.903 | 0.86 | air |  |
| 5 | infinity | 1.87 | air | stop |
| 6 | 7.059 | 3.42 | 1.77621 / 49.6 | element 3 |
| 7 | -6.395 | 0.65 | 1.81263 / 25.4 | element 4 |
| 8 | 36.339 | 1 | air |  |
| 9 | 7.925 | 1.5 | 1.5114 / 52.3 | element 5, asphere |
| 10 | 18.83 | 7.86 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.815E-04 | 3.351E-06 | -5.326E-08 | 1.53E-09 |
| 3 | 0 | -5.64E-04 | -5.567E-05 | 2.694E-06 | 6.969E-10 |
| 9 | 0 | -1.688E-03 | 1.495E-05 | -2.485E-06 | -7.742E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.1 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_element4 | focal length of element 4 in air |  | -6.646 | mm | 0.0532 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
