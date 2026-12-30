# Miniature camera lens, 6 elements, 4.352 mm, f/2

- lens: US10663692B2/embodiment-2
- source: US10663692B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.352
- f_number: 2
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.352 mm at f/2, with a half field of 38.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.323 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.887 | 0.348 | 2.0964 / 56.3 | element 1, asphere |
| 2 | 2.198 | 0.284 | air | asphere |
| 3 | 2.951 | 0.412 | 1.514 / 56.8 | element 2, asphere |
| 4 | 5.377 | 0.284 | air | asphere |
| 5 | -243.134 | 0.241 | 2.0945 / 21 | element 3, asphere |
| 6 | -241.474 | 0.205 | air | asphere |
| 7 | -2.826 | 0.592 | 1.53 / 58.2 | element 4, asphere |
| 8 | -1.519 | 0.052 | air | asphere |
| 9 | -1.872 | 0.268 | 1.614 / 25.6 | element 5, asphere |
| 10 | -5.309 | 0.232 | air | asphere |
| 11 | 1.83 | 0.961 | 1.5081 / 33.26 | element 6, asphere |
| 12 | 1.895771 | 0.715 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.697 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.4789 | -1.0882437E-02 | 6.828088E-03 | -1.1199013E-02 | 1.3360725E-02 | -9.989409E-03 | 3.094609E-03 | -3.77439E-04 |
| 2 | 0.72659 | -1.3793188E-02 | -6.5445E-04 | 5.978188E-03 | -3.70239E-04 | -1.2221541E-02 | 8.138772E-03 | -1.83425E-03 |
| 3 | -6.0471 | 4.701751E-03 | -2.6145143E-02 | 2.65031E-03 | 3.7970122E-02 | -6.9240527E-02 | 3.3315777E-02 | -3.751665E-03 |
| 4 | 15.511 | -5.1417413E-02 | -2.8120083E-02 | -3.607144E-02 | 6.0788154E-02 | -6.7114171E-02 | 2.7235836E-02 | -1.807414E-03 |
| 5 | -747430 | -6.148411E-02 | -2.1004019E-02 | -5.0378346E-02 | -7.876449E-03 | 2.4958662E-02 | 2.923706E-03 | -2.612063E-03 |
| 6 | -3904000 | -3.6864731E-02 | 4.4262658E-02 | -1.4138368E-01 | 1.510262E-01 | -8.6816799E-02 | 2.1491903E-02 | 3.87608E-04 |
| 7 | 3.3831 | -1.6988972E-02 | 5.0014693E-02 | 7.2974214E-02 | -5.9539213E-02 | -1.2666417E-02 | 2.0910913E-02 | -3.463592E-03 |
| 8 | -0.51774 | 4.086046E-03 | -3.8502387E-02 | 6.0093349E-02 | -3.7425037E-02 | 1.778235E-02 | -3.014074E-03 | -9.6871E-06 |
| 9 | -7.3444 | 1.8350339E-02 | -1.9393182E-01 | 3.6239786E-01 | -4.3042071E-01 | 3.0184068E-01 | -1.1179691E-01 | 1.666673E-02 |
| 10 | -0.019041 | -1.5169212E-01 | 2.3840051E-01 | -2.568233E-01 | 1.7106128E-01 | -6.3874961E-02 | 1.23E-02 | -9.66E-04 |
| 11 | -14.402 | -1.5169212E-01 | 3.0895892E-02 | -2.140374E-03 | -2.72881E-04 | 1.12E-05 | 7.58E-06 | -6.72E-07 |
| 12 | -4.943 | -1.0590706E-01 | 1.6444854E-02 | -2.992222E-03 | 3.19944E-04 | -1.73E-05 | 4.44E-07 | -1.15E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.352 | mm | 0.0174 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15169212), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
