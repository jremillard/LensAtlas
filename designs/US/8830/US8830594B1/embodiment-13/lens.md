# Miniature camera lens, 6 elements, 3.21 mm, f/2.4

- lens: US8830594B1/embodiment-13
- source: US8830594B1
- example: Embodiment 13, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 2.4
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.21 mm at f/2.4, with a half field of
41.6 degrees.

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
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.137 | 0.352 | 1.53 / 55.8 | element 1, asphere |
| 2 | 3.23 | 0.05 | air | asphere |
| 3 | infinity | 0.102 | air | stop |
| 4 | 1.66 | 0.312 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.183 | 0.237 | air | asphere |
| 6 | -90.781 | 0.55 | 1.514 / 56.8 | element 3, asphere |
| 7 | -1.608 | 0.16 | air | asphere |
| 8 | -0.683 | 0.448 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.586 | 0.03 | air | asphere |
| 10 | 2.024 | 0.588 | 1.544 / 55.9 | element 5, asphere |
| 11 | 13.863 | 0.056 | air | asphere |
| 12 | 1.231 | 0.574 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.059 | 0.8 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.413 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.32369 | -2.9816E-02 | -4.6453E-02 | 3.5134E-01 | -1.2217E+00 | 1.6808E+00 | -9.8323E-01 | 0 |
| 2 | -33.014 | -1.2661E-01 | -1.8818E-03 | -1.909E-02 | -2.5812E-01 | 3.1945E-01 | -3.0678E-01 | 0 |
| 4 | -2.2862 | -2.2429E-01 | -3.671E-01 | 1.3986E+00 | -3.6262E+00 | 4.1684E+00 | -2.1307E+00 | -2.1612E-04 |
| 5 | -2.965 | -8.2795E-02 | -3.2066E-01 | 3.7469E-01 | -4.9542E-01 | 3.066E-01 | -1.0915E-01 | 0 |
| 6 | -50 | -7.6276E-02 | 1.1291E-01 | -5.5344E-01 | 6.7282E-01 | -5.5056E-01 | 1.7098E-01 | 1.6736E-05 |
| 7 | -2.2371 | -1.4585E-01 | 4.1876E-02 | 4.5166E-02 | -1.9128E-01 | 1.0973E-01 | -1.616E-03 | -2.0701E-07 |
| 8 | -1.4784 | 1.2768E-01 | -2.1022E-01 | 4.3008E-01 | -4.4507E-01 | 2.6851E-01 | -6.9377E-02 | 0 |
| 9 | -1.0308 | -6.3785E-02 | 1.3933E-01 | -1.1875E-01 | 1.1084E-01 | -4.9706E-02 | 7.9748E-03 | 0 |
| 10 | -11.104 | 9.3463E-02 | -1.3403E-01 | 6.1669E-02 | -1.2108E-02 | -1.8768E-03 | 1.4852E-03 | -2.1612E-04 |
| 11 | -2.9042 | 1.9215E-01 | -2.2691E-01 | 1.1744E-01 | -3.6091E-02 | 6.5417E-03 | -5.942E-04 | 1.6736E-05 |
| 12 | -2.8445 | -1.9279E-01 | 6.7919E-02 | -1.0788E-02 | 8.5287E-04 | -3.7098E-05 | 2.7931E-06 | -2.0701E-07 |
| 13 | -3.3154 | -1.3123E-01 | 5.545E-02 | -1.4629E-02 | 2.4698E-03 | -2.577E-04 | 1.5502E-05 | -4.2195E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
