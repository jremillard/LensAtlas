# Miniature camera lens, 6 elements, 4.56 mm, f/2.43

- lens: US8941928B2/example-5
- source: US8941928B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.56
- f_number: 2.43
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.56 mm at f/2.43, with a half field of 36.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.43 (focal length divided by entrance pupil diameter).
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.8810 | 0.69 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 16.9436 | 0.101 | air | asphere |
| 4 | 5.1260 | 0.35 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.2211 | 0.292 | air | asphere |
| 6 | 5.0492 | 0.555 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 68.0528 | 0.4 | air | asphere |
| 8 | -6.4843 | 0.866 | 1.53391 / 55.89 | element 4, asphere |
| 9 | -1.3472 | 0.113 | air | asphere |
| 10 | -2.0734 | 0.45 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -3.6255 | 0.238 | air | asphere |
| 12 | -90.5233 | 0.603 | 1.53391 / 55.89 | element 6, asphere |
| 13 | 1.5446 | 0.7 | air | asphere |
| 14 | infinity | 0.11 | 1.51633 / 64.14 | filter or cover glass |
| 15 | infinity | 0.085 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.4858283 | -4.542022E-02 | 2.227971E-01 | -4.63777E-01 | 5.362708E-01 | -2.999838E-01 | 1.018924E-01 | -7.059193E-02 | 3.877648E-02 |
| 3 | 0 | -3.552389E-03 | -2.69095E-02 | 6.413825E-02 | -1.071136E-02 | -1.948448E-02 | -4.498803E-03 | 9.999419E-03 | -2.039262E-03 |
| 4 | -6.651141 | 3.241612E-02 | -2.892348E-01 | 6.548667E-01 | -9.679633E-01 | 9.575763E-01 | -6.083143E-01 | 2.124178E-01 | -3.759785E-02 |
| 5 | -20.86467 | 5.366396E-02 | -8.288844E-02 | 5.649746E-01 | -1.232282E+00 | 1.360768E+00 | -7.932216E-01 | 2.126767E-01 | -1.497397E-02 |
| 6 | 1.873981 | 3.060458E-02 | -1.018024E-01 | -8.112926E-02 | 5.452568E-01 | -8.077608E-01 | 5.281818E-01 | -1.250287E-01 | 6.825983E-04 |
| 7 | 0 | -1.865238E-01 | 9.113655E-01 | -2.694372E+00 | 4.791181E+00 | -5.592787E+00 | 4.240654E+00 | -1.923964E+00 | 3.997009E-01 |
| 8 | 5.933568 | -1.928485E-02 | 3.339912E-02 | 5.935725E-02 | -3.327654E-01 | 4.184911E-01 | -2.199863E-01 | 3.049038E-02 | 3.917494E-03 |
| 9 | -11.88132 | 2.861973E-01 | -3.904652E-01 | -8.384052E-02 | 2.813597E-01 | -1.287938E-01 | 4.636963E-02 | -2.281636E-02 | 4.729575E-03 |
| 10 | -38.58622 | 3.330488E-01 | -2.102184E-01 | -2.372912E-01 | 1.298247E-01 | 5.859805E-02 | -3.079854E-02 | -4.494786E-03 | 2.391999E-03 |
| 11 | -51.00001 | 2.009924E-01 | -1.192349E-01 | -1.256311E-01 | 5.76691E-02 | 2.528992E-02 | -1.046181E-02 | -1.588111E-03 | 6.353772E-04 |
| 12 | 0 | 1.715498E-01 | -4.826053E-01 | 2.630428E-01 | -4.335033E-03 | -4.357778E-02 | 2.099193E-02 | -5.140682E-03 | 5.434476E-04 |
| 13 | -7.184508 | 5.195024E-02 | -2.309797E-01 | 1.959186E-01 | -6.795436E-02 | 1.223607E-03 | 6.476056E-03 | -1.909037E-03 | 1.793178E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.56 | mm | 0.0182 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
