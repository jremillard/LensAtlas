# Miniature camera lens, 7 elements, 5.35 mm, f/2.06

- lens: US11789238B2/embodiment-3
- source: US11789238B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.35
- f_number: 2.06
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co, , Ltd from the patent "Electronic imaging
apparatus including seven lenses of +−+++−−, +−−+−+−, +−+−++−, +−++++−, −++−+− −, +++−++−, −++−++−
or +++−+−− refractive powers". It has 7 elements and 14 aspheric surfaces. The focal length is 5.35
mm at f/2.06, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5193 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7341 | 0.7576 | 1.547 / 56.11 | element 1, asphere |
| 2 | 11.969 | 0.0622 | air | asphere |
| 3 | 14.2307 | 0.24 | 1.668 / 20.4 | element 2, asphere |
| 4 | 3.8509 | 0.1379 | air | asphere |
| 5 | 9.542 | 0.3687 | 1.547 / 56.11 | element 3, asphere |
| 6 | -300 | 0.2148 | air | asphere |
| 7 | -359.5294 | 0.3205 | 1.646 / 23.49 | element 4, asphere |
| 8 | 58.0123 | 0.3326 | air | asphere |
| 9 | -5.8794 | 0.2637 | 1.668 / 20.4 | element 5, asphere |
| 10 | -4.9514 | 0.4645 | air | asphere |
| 11 | -4.789 | 0.3888 | 1.547 / 56.11 | element 6, asphere |
| 12 | -4.0932 | 0.6565 | air | asphere |
| 13 | -6.1442 | 0.5575 | 1.537 / 55.74 | element 7, asphere |
| 14 | 3.8132 | 0.3047 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.17 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.9079 | 1.8835E-02 | -6.7617E-03 | 4.1328E-02 | -1.1066E-01 | 1.7959E-01 | -1.7967E-01 | 1.0719E-01 | -3.4964E-02 |
| 2 | 8.1954 | -1.8584E-02 | 7.5922E-02 | -1.2052E-01 | 1.9402E-01 | -3.0806E-01 | 3.6702E-01 | -2.7206E-01 | 1.0776E-01 |
| 3 | 8.9539 | -3.2669E-02 | 1.1867E-01 | -1.4474E-01 | 1.1632E-01 | -8.9686E-02 | 1.2734E-01 | -1.431E-01 | 7.6914E-02 |
| 4 | 0.8593 | -3.0886E-02 | 1.1365E-01 | -2.807E-01 | 8.7269E-01 | -2.0019E+00 | 3.054E+00 | -2.7666E+00 | 1.3189E+00 |
| 5 | 7.3771 | -4.9099E-03 | 9.6632E-02 | -3.1254E-01 | 1.2123E+00 | -2.7438E+00 | 3.9843E+00 | -3.4607E+00 | 1.6113E+00 |
| 6 | 25 | -8.5866E-03 | -6.2319E-03 | 2.0396E-01 | -6.2898E-01 | 1.379E+00 | -1.902E+00 | 1.6612E+00 | -8.314E-01 |
| 7 | 25 | -1.1112E-01 | -8.7982E-03 | -3.1786E-03 | 1.349E-01 | -4.0397E-01 | 5.5412E-01 | -3.3997E-01 | 4.6097E-02 |
| 8 | -6.6699 | -9.0678E-02 | -9.3694E-02 | 3.7555E-01 | -1.1205E+00 | 2.1453E+00 | -2.6293E+00 | 1.9935E+00 | -8.5083E-01 |
| 9 | -87.8536 | -8.5062E-02 | -1.4915E-01 | 5.0469E-01 | -1.2998E+00 | 2.1157E+00 | -2.2676E+00 | 1.5197E+00 | -5.773E-01 |
| 10 | -64.7339 | -8.8232E-02 | -1.8564E-02 | 3.9334E-02 | -7.9994E-03 | -8.1871E-02 | 1.2907E-01 | -9.344E-02 | 3.4516E-02 |
| 11 | -34.5685 | -8.9608E-02 | -5.6749E-02 | -2.5995E-02 | 1.8732E-01 | -2.9151E-01 | 2.4834E-01 | -1.2262E-01 | 3.2279E-02 |
| 12 | 1.6108 | 5.8891E-03 | -1.0585E-01 | 1.2123E-01 | -9.6358E-02 | 5.7342E-02 | -2.2556E-02 | 5.3626E-03 | -6.9584E-04 |
| 13 | -8.2042 | -7.173E-02 | 2.3332E-02 | -2.6061E-03 | 2.1195E-04 | -9.1134E-05 | 2.3442E-05 | -2.7785E-06 | 1.5982E-07 |
| 14 | -23.0835 | -5.5129E-02 | 2.2645E-02 | -7.5932E-03 | 1.9155E-03 | -3.5703E-04 | 4.6379E-05 | -3.8555E-06 | 1.8058E-07 |

| surface | A20 |
|---|---|
| 1 | 4.743E-03 |
| 2 | -1.7272E-02 |
| 3 | -1.5153E-02 |
| 4 | -2.5367E-01 |
| 5 | -3.0785E-01 |
| 6 | 1.853E-01 |
| 7 | 2.4862E-02 |
| 8 | 1.565E-01 |
| 9 | 9.5399E-02 |
| 10 | -5.1021E-03 |
| 11 | -3.4547E-03 |
| 12 | 3.7787E-05 |
| 13 | -3.6607E-09 |
| 14 | -3.5745E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.35 | mm | 0.0214 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
