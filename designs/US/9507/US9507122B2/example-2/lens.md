# Miniature camera lens, 4 elements, 3.799 mm, f/2.4

- lens: US9507122B2/example-2
- source: US9507122B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.799
- f_number: 2.4
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.799 mm at f/2.4, with a half field of 37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.551 | 0.743 | 1.5346 / 56.16 | element 1, stop, asphere |
| 2 | -4.565 | 0.046 | air | asphere |
| 3 | -5.005 | 0.326 | 1.6142 / 25.58 | element 2, asphere |
| 4 | 4.317 | 0.646 | air | asphere |
| 5 | -2.005 | 1.042 | 1.5441 / 55.98 | element 3, asphere, diffractive |
| 6 | -0.781 | 0.178 | air | asphere |
| 7 | -95.89 | 0.4 | 1.5346 / 56.16 | element 4, asphere, diffractive |
| 8 | 0.94 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.578 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.945 | 2.197E-01 | -2.231E-01 | 2.348E-01 | -1.918E-01 | 0 | 0 | 0 |
| 2 | 0 | 2.103E-01 | -6.203E-01 | 3.325E-01 | 0 | 0 | 0 | 0 |
| 3 | 0 | 3.122E-01 | -6.569E-01 | 2.447E-01 | 1.946E-01 | 0 | 0 | 0 |
| 4 | 18.69 | 1.405E-01 | -9.946E-02 | -1.581E-01 | 2.953E-01 | -1.221E-01 | 0 | 0 |
| 5 | 3.756 | 2.324E-02 | -1.528E-01 | 4.238E-01 | -1.046E+00 | 1.357E+00 | -7.717E-01 | 7.761E-02 |
| 6 | -3.784 | -2.319E-01 | 1.887E-01 | -1.575E-01 | 6.028E-02 | -1.634E-02 | 7.215E-03 | -3.090E-03 |
| 7 | 0 | -7.37E-02 | 1.846E-02 | -8.696E-04 | -1.560E-04 | 0 | 0 | 0 |
| 8 | -6.908 | -8.734E-02 | 4.149E-02 | -1.656E-02 | 4.370E-03 | -7.497E-04 | 7.585E-05 | -3.489E-06 |

| surface | A10 | A12 | A14 | A16 |
|---|---|---|---|---|
| 1 | -1.918E-01 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 1.946E-01 | 0 | 0 | 0 |
| 4 | 2.953E-01 | -1.221E-01 | 0 | 0 |
| 5 | -1.046E+00 | 1.357E+00 | -7.717E-01 | 7.761E-02 |
| 6 | 6.028E-02 | -1.634E-02 | 7.215E-03 | -3.09E-03 |
| 7 | -1.56E-04 | 0 | 0 | 0 |
| 8 | 4.37E-03 | -7.497E-04 | 7.585E-05 | -3.489E-06 |

Diffractive surfaces:

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 5 | -4.532E-03 | 1.002E-02 | -1.037E-02 | -2.507E-02 | 4.208E-02 | 2.948E-02 | -5.270E-02 |
| 7 | -1.116E-03 | 1.253E-03 | -4.794E-04 | -4.633E-06 | 1.673E-05 | 3.038E-06 | -9.908E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.799 | mm | 0.0152 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The diffractive surface has power. A calculation that leaves it out gives other values for `f`.
