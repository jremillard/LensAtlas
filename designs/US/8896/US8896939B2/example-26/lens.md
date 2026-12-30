# Miniature camera lens, 4 elements, 0.86 mm

- lens: US8896939B2/example-26
- source: US8896939B2
- example: Example 26, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.86
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 0.86 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints KA = 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.1498 | 1.25 | 1.7725 / 49.6 | element 1 |
| 2 | 4.2669 | 2.8734 | air |  |
| 3 | -1.8499 | 1.2 | 1.53391 / 55.9 | element 2, asphere |
| 4 | 2.6487 | 0.539 | air | asphere |
| 5 | 1.479 | 2.5673 | 1.6336 | element 3, asphere |
| 6 | 200 | 0.2166 | air | asphere |
| 7 | infinity | 0.2039 | air | stop |
| 8 | -8.1763 | 1.7823 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -0.9287 | 1.2 | air | asphere |
| 10 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.2080988E-01 | -1.4784758E-02 | -1.0885353E-03 | 1.0993172E-05 | 4.5129608E-05 | 1.4976964E-05 | 5.5851156E-07 |
| 4 | -1 | 1.2379169E-01 | 1.1175202E-02 | -5.1820402E-02 | 2.4808675E-02 | 1.5354077E-02 | 3.1693819E-03 | -1.0435783E-03 |
| 5 | -1 | 4.2804392E-02 | -4.9905623E-02 | 5.4198161E-02 | -2.0091797E-03 | -2.4395456E-03 | -3.8025641E-04 | -6.7851413E-04 |
| 6 | -1 | -1.5605966E-02 | 1.7893557E-01 | -2.2989947E-01 | 4.3540592E-02 | 1.5473403E-01 | 2.4372990E-02 | -2.1137109E-01 |
| 8 | -1 | -1.3796547E-02 | -1.5859944E-01 | -9.4275326E-01 | 4.2341516E+00 | -4.3007565E+00 | -6.7831155E+00 | -2.4536428E-01 |
| 9 | -1 | 1.2634772E-02 | -4.0577000E-02 | -3.4331189E-03 | -1.7664321E-02 | 4.4814576E-02 | 1.3538049E-02 | -2.6225873E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -7.5084983E-07 | -2.8253746E-07 | -7.4582071E-08 | 3.1210233E-09 | 7.3169396E-09 | 2.3448836E-09 | 9.5855059E-10 |
| 4 | -1.3959069E-03 | -8.4940586E-04 | -3.8140505E-04 | -1.0968175E-04 | 4.3013184E-06 | 2.2986995E-05 | 3.0172028E-05 |
| 5 | -2.1602480E-04 | 4.6557069E-04 | 1.7863152E-04 | 2.8876900E-05 | -1.3358333E-05 | -1.8520354E-05 | -1.3841079E-05 |
| 6 | -3.1786478E-01 | -2.4542581E-01 | 4.0639775E-02 | 5.6106517E-01 | 1.1563370E+00 | 9.4584517E-01 | 1.0220895E+00 |
| 8 | 2.9614840E+01 | 3.4364730E+01 | -5.1787784E+01 | -1.1752494E+02 | -7.4949932E+01 | 6.7804018E+01 | 2.3901505E+02 |
| 9 | -3.2297434E-02 | -1.8105224E-02 | 4.0338227E-03 | 1.7724115E-02 | 1.7698543E-02 | 9.6976340E-03 | -1.2263719E-03 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -1.0491600E-10 | -1.0220061E-10 | -2.4539504E-11 | 8.2432386E-12 |
| 4 | 1.8715318E-05 | 6.7171828E-06 | -1.8772365E-06 | -2.6774320E-06 |
| 5 | -1.0793291E-05 | -1.0789970E-05 | -3.3790494E-07 | 4.0902160E-06 |
| 6 | -2.4904209E+00 | -3.5933790E+00 | -6.4240868E+00 | 1.0539422E+01 |
| 8 | 6.5876276E+02 | 2.4347176E+02 | -2.4183382E+03 | 1.2952504E+03 |
| 9 | -9.6218071E-03 | -1.0703654E-02 | -6.1350835E-03 | 1.0073497E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.86 | mm | 0.006 | printed | lens table of Example 26 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.68 | mm | 0.0614 | printed | lens table of Example 26 in text.md |
| f_element2 | focal length of element 2 in air |  | -1.87 | mm | 0.015 | printed | lens table of Example 26 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Taken from US9036278B2, which prints the same example, where US8896939B2 has another digit: A17 of
  surface 5 is -1.0793291E-05 (here printed -1.0793291E-09). The other examples of both patents show
  that these are printing faults.
