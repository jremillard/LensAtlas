# Camera lens, 4 elements, 1.14 mm

- lens: US8896939B2/example-8
- source: US8896939B2
- example: Example 8, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.14
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements and one aspheric surface. The focal length is 1.14 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.11 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.397 | 1.3029 | 1.7725 / 49.6 | element 1 |
| 2 | 4.4731 | 2.341 | air |  |
| 3 | 7.9473 | 1.05 | 1.53391 / 55.9 | element 2 |
| 4 | 1.0911 | 0.6925 | air |  |
| 5 | 1.8627 | 2.2296 | 1.614 / 25.5 | element 3 |
| 6 | 15.227 | 0.22 | air | asphere |
| 7 | infinity | 0.2665 | air | stop |
| 8 | -83.4063 | 1.75 | 1.53391 / 55.9 | element 4 |
| 9 | -1.0853 | 1.9 | air |  |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.2163 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A11 | A16 | A20 |
|---|---|---|---|---|---|
| 6 | 0 | 3E+00 | 3E+00 | 3E+00 | 3E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.14 | mm | 0.006 | printed | lens table of Example 8 in text.md |
| f_element1 | focal length of element 1 in air |  | -8.15 | mm | 0.0652 | printed | lens table of Example 8 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.5 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
