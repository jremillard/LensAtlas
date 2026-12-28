# Miniature camera lens, 6 elements, 4.46 mm, f/2.6

- lens: US8385006B2/embodiment-3
- source: US8385006B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.46
- f_number: 2.6
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.46 mm at f/2.6, with a
half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.68524 | 0.542 | 1.544 / 55.9 | element 1, asphere |
| 2 | 76.2903 | 0.008 | air | asphere |
| 3 | infinity | 0.075 | air | stop |
| 4 | 3.4957 | 0.25 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.76332 | 0.199 | air | asphere |
| 6 | 3.3875 | 0.302 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.8605 | 0.448 | air | asphere |
| 8 | -1.88146 | 0.472 | 1.632 / 23.4 | element 4, asphere |
| 9 | -2.59198 | 0.141 | air | asphere |
| 10 | 5.1938 | 0.63 | 1.544 / 55.9 | element 5, asphere |
| 11 | 4.0111 | 0.193 | air | asphere |
| 12 | 1.58319 | 0.536 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.57778 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.406 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.532817 | -5.69598E-03 | -2.46613E-02 | 3.58648E-03 | -3.85316E-02 | 5.47527E-04 | 0 |
| 2 | -1 | -5.26592E-02 | 2.74979E-03 | -3.12279E-02 | -1.31973E-02 | 1.40366E-02 | 0 |
| 4 | -10 | -2.22636E-02 | 9.05107E-02 | -5.80411E-02 | 1.6412E-02 | 3.60695E-02 | 0 |
| 5 | -2.81013 | 3.73435E-02 | 3.98767E-02 | 1.10009E-01 | -1.75759E-01 | 1.43017E-01 | 0 |
| 6 | -1 | -1.2826E-02 | -3.25173E-03 | 9.28602E-03 | 3.55072E-02 | -1.63569E-05 | 0 |
| 7 | -1 | -6.41027E-03 | -1.67201E-02 | 2.22358E-03 | 1.38083E-02 | 1.07848E-02 | 0 |
| 8 | -0.409418 | -4.28663E-02 | 1.78059E-02 | -3.08921E-02 | 3.57849E-02 | -2.63837E-02 | 0 |
| 9 | 2.34374 | -6.88771E-02 | 7.75948E-02 | -2.04321E-02 | 8.85034E-03 | -8.60488E-04 | 0 |
| 10 | 2.34521 | -5.97523E-02 | 1.52538E-03 | 7.06467E-04 | -8.21833E-04 | -5.62729E-05 | 0 |
| 11 | 0 | -4.1729E-02 | -2.28651E-03 | 5.45892E-04 | 6.26931E-06 | -3.3035E-05 | 0 |
| 12 | -5.68341 | -8.48349E-02 | 6.46958E-03 | 3.20023E-04 | -3.00675E-05 | 5.48489E-06 | 0 |
| 13 | -5.03798 | -7.29846E-02 | 8.14468E-03 | -1.41081E-03 | 7.09856E-05 | 2.07934E-05 | -1.664E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.46 | mm | 0.0178 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.16 | mm | 0.0253 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.96 | mm | 0.0477 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.14 | mm | 0.113 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.62 | mm | 0.117 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -39.85 | mm | 0.319 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 25.02 | mm | 0.2 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
