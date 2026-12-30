# Camera lens, 7 elements, 4.27 mm, f/2.5

- lens: US6081374A/table-5
- source: US6081374A
- example: Table 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2.5
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Branch image pickup and view
system". It has 7 elements and 2 aspheric surfaces. The focal length is 4.27 mm at f/2.5, with a
half field of 29.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 1.3 | 1.66625 / 55.2 | element 1, asphere |
| 2 | 4.624 | 2.33 | air |  |
| 3 | 6.7 | 1.2 | 1.78472 / 25.7 | element 2 |
| 4 | 8.58 | 12.64 | air |  |
| 5 | 6.818 | 1.75 | 1.804 / 46.6 | element 3 |
| 6 | -117.78 | 0.2 | air |  |
| 7 | -13.7 | 0.8 | 1.68893 / 31.1 | element 4 |
| 8 | 6.08 | 0.26 | air |  |
| 9 | 11.166 | 1.7 | 1.7725 / 49.6 | element 5 |
| 10 | -11.166 | 0.8 | air |  |
| 11 | infinity | 5.6 | 1.51633 / 64.1 |  |
| 12 | infinity | 0.99 | air |  |
| 13 | 11.306 | 2.17 | 1.72916 / 54.7 | element 6 |
| 14 | -11.306 | 0.08 | air |  |
| 15 | -9.68 | 0.8 | 1.84666 / 23.8 | element 7 |
| 16 | infinity | 0.7 | air |  |
| 17 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 18 | infinity | 1.37 | 1.49782 / 66.8 |  |
| 19 | infinity | 0.1 | air |  |
| 20 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 21 | infinity | 1.200931 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.91E-04 | 0 | -7.2E-08 |
| 21 | 0 | 5.62E-05 | 1.79E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | lens table of Table 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.2 | mm | 0.051 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
