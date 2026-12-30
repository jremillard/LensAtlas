# Camera lens, 6 elements, 4.881 mm

- lens: US12061317B2/table-4
- source: US12061317B2
- example: Example 2 (Table 4), in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.881
- f_number: not given
- half_field_deg: 60.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly". It
has 6 elements and 5 aspheric surfaces. The focal length is 4.881 mm, with a half field of 60.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/2 for drawings.
- Half field: 60.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.0643 | 1.5 | 1.8 / 46.57 | element 1 |
| 2 | 4.9924 | 2.2908 | air |  |
| 3 | 6.5 | 2.1808 | 1.81 / 41 | element 2, asphere |
| 4 | 3.7016 | 5.9783 | air | asphere |
| 5 | 11.434 | 3.2988 | 1.74 / 49.34 | element 3, asphere |
| 6 | -11.434 | 0.1214 | air | asphere |
| 7 | infinity | 0.2641 | air | stop |
| 8 | 8.5 | 5 | 1.5 / 81.59 | element 4 |
| 9 | -8.5 | 0.8 | 1.81 / 22.69 | element 5 |
| 10 | 8.8181 | 1.9125 | 1.52 / 64.21 | element 6 |
| 11 | -11.5649 | 1.0035 | air | asphere |
| 12 | infinity | 0.55 | 1.62 / 63.42 |  |
| 13 | infinity | 1.5131 | air |  |
| 14 | infinity | 0.4 | 1.52 / 64.21 |  |
| 15 | infinity | 3.5594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.0118 | 4.02E-04 | -3.52E-05 | 9.29E-07 | -1.15E-07 | 1.82E-09 |
| 4 | -0.9914 | 2.16E-03 | -3.47E-05 | -4.6E-06 | -4.56E-07 | 2.69E-08 |
| 5 | 6.4835 | -4.07E-05 | 6.76E-05 | -9.86E-06 | 7.38E-07 | -2.29E-08 |
| 6 | -8.8025 | 1.35E-04 | -2.68E-05 | 1.77E-05 | -1.86E-06 | 7.75E-08 |
| 11 | 0.4949 | 1.33E-03 | -6.9E-05 | 1.36E-05 | -1.17E-06 | 3.1E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.881 | mm | 0.0195 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Half of the picture diagonal: 4.489 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
