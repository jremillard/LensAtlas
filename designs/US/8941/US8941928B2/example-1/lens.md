# Miniature camera lens, 6 elements, 4.518 mm, f/2.43

- lens: US8941928B2/example-1
- source: US8941928B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.518
- f_number: 2.43
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.518 mm at f/2.43, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.8752 | 0.65 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 15.9866 | 0.1 | air | asphere |
| 4 | 5.1292 | 0.35 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.2174 | 0.283 | air | asphere |
| 6 | 5.0229 | 0.55 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 134.2462 | 0.432 | air | asphere |
| 8 | -6.5626 | 0.829 | 1.53391 / 55.89 | element 4, asphere |
| 9 | -1.3461 | 0.108 | air | asphere |
| 10 | -2.0863 | 0.45 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -3.6229 | 0.239 | air | asphere |
| 12 | -51.8168 | 0.607 | 1.53391 / 55.89 | element 6, asphere |
| 13 | 1.5621 | 0.7 | air | asphere |
| 14 | infinity | 0.11 | 1.51633 / 64.14 | filter or cover glass |
| 15 | infinity | 0.095 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.4806891 | -5.447354E-02 | 2.292691E-01 | -4.42762E-01 | 5.114856E-01 | -3.218191E-01 | 1.334849E-01 | -6.204166E-02 | 2.532968E-02 |
| 3 | 49 | 1.543536E-03 | -2.799014E-02 | 5.96559E-02 | -9.392961E-03 | -1.781365E-02 | -5.077875E-03 | 9.837076E-03 | -1.977382E-03 |
| 4 | -5.83484 | 3.631121E-02 | -2.888645E-01 | 6.500453E-01 | -9.680495E-01 | 9.606194E-01 | -6.096039E-01 | 2.128046E-01 | -3.774622E-02 |
| 5 | -20.91332 | 5.74403E-02 | -8.074278E-02 | 5.551735E-01 | -1.221753E+00 | 1.346759E+00 | -7.80908E-01 | 2.086885E-01 | -1.482585E-02 |
| 6 | 1.323272 | 3.118464E-02 | -9.413811E-02 | -7.916748E-02 | 5.320772E-01 | -8.019909E-01 | 5.270956E-01 | -1.230446E-01 | -1.540664E-04 |
| 7 | -51 | -1.902592E-01 | 9.177869E-01 | -2.688716E+00 | 4.791208E+00 | -5.606875E+00 | 4.249326E+00 | -1.924712E+00 | 3.995757E-01 |
| 8 | 8.060323 | -1.779618E-02 | 3.698928E-02 | 5.935935E-02 | -3.345528E-01 | 4.194717E-01 | -2.204471E-01 | 3.072058E-02 | 3.865754E-03 |
| 9 | -11.86102 | 2.825335E-01 | -3.895047E-01 | -8.22572E-02 | 2.78132E-01 | -1.268307E-01 | 4.540316E-02 | -2.23277E-02 | 4.625191E-03 |
| 10 | -38.08039 | 3.300025E-01 | -2.117554E-01 | -2.354852E-01 | 1.30817E-01 | 5.821524E-02 | -3.125579E-02 | -4.412599E-03 | 2.430382E-03 |
| 11 | -51 | 2.011025E-01 | -1.215072E-01 | -1.245902E-01 | 5.805158E-02 | 2.501786E-02 | -1.049155E-02 | -1.56148E-03 | 6.329388E-04 |
| 12 | 49.00001 | 1.628297E-01 | -4.879558E-01 | 2.705169E-01 | -5.021173E-03 | -4.466052E-02 | 2.144666E-02 | -5.24901E-03 | 5.577315E-04 |
| 13 | -7.18533 | 5.186734E-02 | -2.628894E-01 | 2.290197E-01 | -7.993293E-02 | 9.233303E-04 | 8.076087E-03 | -2.437536E-03 | 2.401122E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.518 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
