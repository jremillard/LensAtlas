# Miniature camera lens, 5 elements, 3.909 mm, f/2.4

- lens: US9329363B2/example-7
- source: US9329363B2
- example: Example 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.909
- f_number: 2.4
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.909 mm at f/2.4, with a half field of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.114 | air | stop |
| 2 | 2.00699 | 0.782 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -3.06209 | 0.102 | air | asphere |
| 4 | -7.23751 | 0.305 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 4.22966 | 0.467 | air | asphere |
| 6 | -1.46757 | 0.453 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -1.06226 | 0.1 | air | asphere |
| 8 | -33.22561 | 0.394 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -245.96706 | 0.312 | air | asphere |
| 10 | 5.05923 | 0.55 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.46783 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.532 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|
| 2 | -9.8745876 | -1.6503152E-02 | 8.3395354E-01 | -2.5971182E+00 | 3.603265E+00 | -2.5406219E+00 | 6.3075225E-01 |
| 3 | 6.5237733 | -2.9250719E-02 | 2.5141911E-01 | -1.7553789E+00 | 3.3714603E+00 | -2.7533548E+00 | 8.4634195E-01 |
| 4 | -21.000005 | 8.6379225E-02 | 8.2639383E-02 | -1.4829539E+00 | 2.6997139E+00 | -1.7669708E+00 | 4.3307841E-01 |
| 5 | -21.000007 | 2.2490019E-01 | -3.2380897E-01 | 5.1927483E-01 | -8.3394954E-01 | 7.6550471E-01 | -2.116372E-01 |
| 6 | -2.6186042 | -3.5223195E-02 | -1.6043872E-02 | 4.7761051E-01 | -6.4578307E-01 | 4.2517736E-01 | -1.3899374E-01 |
| 7 | -4.5511233 | -2.7638525E-01 | 2.9647131E-01 | 8.3181862E-02 | -4.0839633E-01 | 5.3017376E-01 | -2.2680033E-01 |
| 8 | -21.000007 | 1.7229206E-01 | -3.8839044E-01 | 5.0323344E-01 | -4.1459313E-01 | 1.8608912E-01 | -3.3776365E-02 |
| 9 | 19.000009 | 1.7331928E-04 | -2.0932579E-01 | 4.627526E-01 | -4.2297352E-01 | 1.7831139E-01 | -2.8477497E-02 |
| 10 | 3.6168016 | -1.9460245E-01 | -1.3858203E-01 | 4.5770968E-01 | -3.5494081E-01 | 1.2233297E-01 | -1.6315231E-02 |
| 11 | -5.9482841 | -1.761658E-01 | 1.6202473E-01 | -6.7435584E-02 | 1.4183206E-02 | -1.4375223E-03 | 4.4010808E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.909 | mm | 0.0156 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.17 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
