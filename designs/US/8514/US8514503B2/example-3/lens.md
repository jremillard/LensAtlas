# Miniature camera lens, 4 elements, 4.916 mm, f/2.8

- lens: US8514503B2/example-3
- source: US8514503B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.916
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens, imaging apparatus and
information terminal apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is
4.916 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.669 | 0.807 | 1.531 / 55.35 | element 1, asphere |
| 2 | 56.301 | 0.1 | air | asphere |
| 3 | 8.065 | 0.479 | 1.614 / 25.3 | element 2, asphere |
| 4 | 2.492 | 0.905 | air | asphere |
| 5 | -9.433 | 1.04 | 1.531 / 55.35 | element 3, asphere |
| 6 | -2.932 | 0.539 | air | asphere |
| 7 | -997.097 | 0.494 | 1.51 / 56.45 | element 4, asphere |
| 8 | 2.311 | 0.7 | air | asphere |
| 9 | infinity | 0.145 | 1.516 / 64.14 |  |
| 10 | infinity | 0.077 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.83381396 | -2.55993177E-03 | 3.39153256E-02 | -1.26077568E-02 | -3.74890419E-02 | 1.01435807E-01 | -8.35839563E-02 | 2.62850518E-02 |
| 2 | -100 | -5.25647753E-03 | 2.72968579E-03 | 1.90819216E-02 | -9.54273589E-02 | 3.35552254E-03 | -4.07083161E-02 | 1.23585151E-01 |
| 3 | -0.81814305 | -1.54517461E-02 | 4.45247606E-02 | -9.67671358E-02 | 7.49713066E-02 | -1.22715958E-01 | -5.64327635E-02 | 1.86340646E-01 |
| 4 | -3.34371313 | 3.07822372E-02 | -6.38293342E-02 | 2.37006602E-01 | -1.63457088E-01 | -7.02305255E-02 | 6.04908006E-02 | 9.07732932E-02 |
| 5 | -11.0018192 | -9.46040998E-03 | -3.58971053E-02 | 1.19953996E-02 | 3.58496127E-02 | -7.71056863E-02 | 4.55743492E-03 | 5.89604885E-02 |
| 6 | -51.0007642 | -1.81496725E-01 | 4.10179562E-03 | 6.79450116E-02 | -2.96044194E-02 | -1.41404015E-02 | 5.93030714E-03 | 7.98386553E-03 |
| 7 | -91 | -1.81648339E-01 | -2.77333797E-02 | -9.70248729E-03 | 1.71259815E-02 | 1.05380589E-02 | -2.84802002E-03 | -1.23426585E-03 |
| 8 | -10.46587261 | -9.86405231E-02 | 1.69107875E-02 | -2.71555647E-02 | 2.62429484E-02 | -1.47509003E-02 | 2.04719373E-03 | 1.38676493E-03 |

| surface | A10 |
|---|---|
| 1 | -9.03848751E-03 |
| 2 | -7.37130151E-02 |
| 3 | -8.45130606E-02 |
| 4 | -4.78779928E-02 |
| 5 | -3.15370223E-02 |
| 6 | -3.19914563E-03 |
| 7 | 2.23804184E-04 |
| 8 | -4.408889E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.916 | mm | 0.0197 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
