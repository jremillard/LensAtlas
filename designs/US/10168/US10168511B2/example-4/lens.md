# Wide-angle lens, 10 elements, 2.427 mm, f/2.3

- lens: US10168511B2/example-4
- source: US10168511B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.427
- f_number: 2.3
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 6 aspheric surfaces. The focal length is 2.427 mm at f/2.3, with a half field of
56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.28675 | 1.014 | 1.76195 / 39.75 | element 1 |
| 2 | 3.44528 | 0.918 | air |  |
| 3 | 54.28958 | 0.572 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.96842 | 2.704 | air | asphere |
| 5 | -11.17232 | 0.769 | 1.59282 / 68.62 | element 3 |
| 6 | 5.92758 | 0.249 | air |  |
| 7 | 6.97163 | 2.254 | 1.883 / 40.76 | element 4 |
| 8 | -8.67334 | 2.197 | air |  |
| 9 | infinity | 0.225 | air | stop |
| 10 | 9.9267 | 0.946 | 1.53112 / 55.3 | element 5, asphere |
| 11 | -5.51831 | 0.225 | air | asphere |
| 12 | -8.44517 | 0.563 | 1.804 / 44.67 | element 6 |
| 13 | 3.67668 | 2.223 | 1.497 / 81.54 | element 7 |
| 14 | -4.69168 | 0.225 | air |  |
| 15 | 5.72821 | 2.245 | 1.4971 / 81.56 | element 8, asphere |
| 16 | -3.59461 | 0.225 | air | asphere |
| 17 | -4.99682 | 0.563 | 1.80401 / 39.38 | element 9 |
| 18 | 5.51616 | 2.342 | 1.497 / 81.54 | element 10 |
| 19 | -5.70469 | 3.168 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 6.3467644E-02 | -2.0302048E-02 | -4.2245429E-03 | 3.2379128E-03 | 9.3237854E-05 | -2.972395E-04 |
| 4 | -5.6625881 | 9.4599599E-04 | 7.2544919E-02 | -4.7679014E-03 | -1.582928E-02 | 4.1591869E-03 | 2.6739984E-03 | -1.3091898E-03 |
| 10 | 0 | 2.838163E-17 | -6.5255337E-03 | -6.7018768E-03 | 5.1131605E-03 | -3.3306746E-03 | 1.1372324E-04 | 1.2691234E-03 |
| 11 | 0 | -4.9329153E-18 | -8.4876305E-03 | -6.0603967E-04 | -5.1252984E-03 | 3.7550491E-03 | 3.3136359E-03 | -6.3055258E-03 |
| 15 | 0 | 0 | -3.349869E-03 | 1.2689144E-03 | 2.8108365E-04 | -1.8787243E-03 | 1.3870363E-03 | -2.2999017E-04 |
| 16 | 0 | -1.8928568E-17 | 3.7995285E-03 | -1.7222049E-03 | 4.9645791E-03 | -5.2028907E-03 | 1.896419E-03 | 3.8859329E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | 1.4526182E-05 | 1.5084924E-05 | -2.1126336E-06 |
| 4 | -6.7733436E-05 | 1.0583795E-04 | -1.3417545E-05 |
| 10 | -2.0661428E-03 | 1.3617306E-03 | -3.5929859E-04 |
| 11 | 2.5966521E-03 | 2.0990285E-05 | -1.6940103E-04 |
| 15 | -1.5661979E-04 | 7.5874038E-05 | -9.7189159E-06 |
| 16 | -5.3692051E-04 | 1.6158069E-04 | -1.668311E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.427 | mm | 0.00971 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
