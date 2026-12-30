# Camera lens, 6 elements, 4.64 mm

- lens: US9632288B2/example-3
- source: US9632288B2
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.64
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 2 aspheric surfaces. The focal length is 4.64 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.25 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.6714 | 1.60001 | 1.9037 / 31.3 | element 1 |
| 2 | 2.9037 | 1.49997 | air |  |
| 3 | 22.7597 | 2.39996 | 1.9037 / 31.3 | element 2 |
| 4 | -8.4694 | 0.5 | air |  |
| 5 | infinity | 1.25 | air | stop |
| 6 | 22.152 | 0.98387 | 1.9229 / 18.9 | element 3 |
| 7 | 6.2 | 0.51 | air |  |
| 8 | infinity | 2.39997 | 1.8061 / 40.9 | element 4, asphere |
| 9 | -5.1371 | 0.10724 | air | asphere |
| 10 | 6.6027 | 3.1 | 1.618 | element 5 |
| 11 | -6.6027 | 0.8 | air |  |
| 12 | -5.2467 | 0.7 | 1.9229 / 18.9 | element 6 |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.97002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 8 | 0 | -1.2696502E-04 | 5.7692717E-04 | 8.5967711E-07 | -2.963118E-04 |
| 9 | 0 | 7.5253811E-04 | -1.5523057E-03 | 4.5510611E-04 | -2.3896013E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.64 | mm | 0.0186 | printed | lens table of Example 3 in text.md |
| f_element3 | focal length of element 3 in air |  | -9.61 | mm | 0.0769 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
