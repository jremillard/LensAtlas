# Miniature camera lens, 6 elements, 4.126 mm, f/2.05

- lens: US9557531B2/example-5
- source: US9557531B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.126
- f_number: 2.05
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.126 mm at f/2.05, with a half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.35 | air | stop |
| 2 | 1.54477 | 0.643 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.78451 | 0.199 | air | asphere |
| 4 | -60.2222 | 0.207 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.68532 | 0.311 | air | asphere |
| 6 | 3.96121 | 0.516 | 1.544 / 55.9 | element 3, asphere |
| 7 | 49.41029 | 0.434 | air | asphere |
| 8 | -1.99473 | 0.347 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.21969 | 0.206 | air | asphere |
| 10 | -5.89726 | 0.443 | 1.64 / 23.3 | element 5, asphere |
| 11 | 100.40489 | 0.157 | air | asphere |
| 12 | 1.53351 | 0.263 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.94119 | 0.632 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2481871 | 2.4908812E-03 | 0 | -9.9916356E-02 | 0 | 2.5246838E-01 | 0 | -3.7628419E-01 |
| 3 | -89.999485 | -7.4502631E-02 | 0 | 1.5494162E-01 | 0 | -2.9061309E-01 | 0 | 3.7432741E-01 |
| 4 | -107477.09 | -2.7328174E-01 | 0 | 9.266425E-01 | 0 | -1.6230977E+00 | 0 | 1.9744466E+00 |
| 5 | 0 | -1.9065496E-01 | 0 | 6.9855942E-01 | 0 | -8.1146297E-01 | 0 | 7.1220815E-01 |
| 6 | -2.8741261 | -1.8967466E-01 | 0 | 2.5729488E-01 | 0 | -4.9650611E-01 | 0 | 6.8375357E-01 |
| 7 | 0 | -1.2524909E-01 | 0 | -1.1763138E-02 | 0 | 4.8023947E-03 | 0 | 5.4052408E-03 |
| 8 | -1.023131142 | -3.3844839E-02 | 0 | -1.159615E-01 | 0 | -6.3049479E-03 | 0 | 2.3720306E-01 |
| 9 | -0.68395835 | 9.8940786E-02 | 0 | -1.6260113E-01 | 0 | 1.0898603E-01 | 0 | 2.4814881E-02 |
| 10 | 15.780227 | 1.7256663E-01 | -9.1005805E-02 | -3.1111447E+00 | 1.1980515E+01 | -2.0891028E+01 | 1.7808064E+01 | -3.6394634E+00 |
| 11 | 0 | -7.5264498E-01 | 2.6034149E+00 | -5.5215954E+00 | 7.4618875E+00 | -6.1755293E+00 | 2.9452798E+00 | -1.2111672E+00 |
| 12 | -2.90431 | -3.0086086E+00 | 1.0093402E+01 | -2.0742635E+01 | 2.7442024E+01 | -2.0555639E+01 | 3.9058319E+00 | 6.611269E+00 |
| 13 | -4.25107 | -1.5166048E+00 | 4.1924144E+00 | -5.9015266E+00 | 4.6608391E+00 | -1.7851387E+00 | -5.8880972E-02 | 3.3972419E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.7966812E-01 | 0 | -9.0221761E-02 | 0 | 0 |
| 3 | 0 | -2.8757777E-01 | 0 | 8.2232128E-02 | 0 | 0 |
| 4 | 0 | -1.485839E+00 | 0 | 4.8636638E-01 | 0 | 0 |
| 5 | 0 | -4.9832031E-01 | 0 | 1.9770562E-01 | 0 | 0 |
| 6 | 0 | -5.4235403E-01 | 0 | 1.6527449E-01 | 0 | 0 |
| 7 | 0 | -7.8572102E-03 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.6103956E-01 | 0 | 3.0836065E-02 | 0 | 0 |
| 9 | 0 | -1.9546337E-02 | 0 | 3.1474758E-05 | 0 | 0 |
| 10 | -4.856016E+00 | 7.7503662E-01 | 4.837096E+00 | -4.3794117E+00 | 1.5664405E+00 | -2.1061438E-01 |
| 11 | 1.057062E+00 | -6.1087705E-01 | -4.9868201E-02 | 2.1088759E-01 | -8.6390919E-02 | 1.1632466E-02 |
| 12 | -5.1892614E+00 | 4.5585152E-01 | 1.1116007E+00 | -6.0638701E-01 | 1.3319867E-01 | -1.1358565E-02 |
| 13 | -1.0577007E-01 | -5.5183755E-03 | 7.0235462E-03 | 2.9748867E-04 | -5.6219452E-04 | 7.2780601E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.126 | mm | 0.0165 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.032 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
