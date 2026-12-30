# Miniature camera lens, 6 elements, 4.276 mm, f/2.04

- lens: US10007091B2/table-5
- source: US10007091B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.276
- f_number: 2.04
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AO ETHER OPTRONICS (SHENZHEN) LIMITED from the patent "Lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.276 mm at f/2.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.04 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.316141 | air | stop |
| 2 | 1.915520 | 0.457334 | 1.658 / 57.333 | element 1, asphere |
| 3 | 3.872415 | 0.310759 | air | asphere |
| 4 | 6.148997 | 0.214675 | 1.640 / 23.527 | element 2, asphere |
| 5 | 3.420655 | 0.249747 | air | asphere |
| 6 | 8.468975 | 0.635668 | 1.544 / 56.094 | element 3, asphere |
| 7 | -4.057522 | 0.372826 | air | asphere |
| 8 | -0.987937 | 0.366003 | 1.640 / 23.527 | element 4, asphere |
| 9 | -1.478943 | 0.079935 | air | asphere |
| 10 | 2.351900 | 0.576456 | 1.535 / 55.711 | element 5, asphere |
| 11 | 52.433536 | 0.646401 | air | asphere |
| 12 | -56.592211 | 0.488234 | 1.535 / 55.711 | element 6, asphere |
| 13 | 2.417712 | 0.25 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.167 | filter or cover glass |
| 15 | infinity | 0.638283 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.6898 | 1.5972E-02 | 8.764E-03 | -5.1E-04 | 1.565E-03 | 1.915E-03 | -2.86E-03 |
| 3 | 1.794042 | -2.61E-02 | 6.236E-03 | 1.6396E-02 | -4.751E-02 | 4.0703E-02 | -1.69E-02 |
| 4 | -59.4441 | -1.2713E-01 | 5.9558E-02 | 1.7351E-02 | -4.555E-02 | 1.5875E-02 | -4E-04 |
| 5 | -14.636 | -8.857E-02 | 6.4709E-02 | -4.22E-03 | 3.996E-02 | -6.167E-02 | 2.7112E-02 |
| 6 | 0 | -1.321E-02 | -3.33E-02 | 1.6009E-02 | 1.7941E-02 | -2.798E-02 | 1.0209E-02 |
| 7 | -4.15704 | 1.6763E-02 | -1.187E-02 | -1.002E-02 | 8.227E-03 | -3.94E-03 | 1.412E-03 |
| 8 | -2.35523 | 1.23794E-01 | -1.2571E-01 | 9.3039E-02 | -3.497E-02 | 7.437E-03 | -8.1E-04 |
| 9 | -3.60075 | 2.0482E-02 | -4.724E-02 | 3.7527E-02 | -7.03E-03 | -4.9E-04 | 1.64E-04 |
| 10 | -0.47867 | -4.419E-02 | 1.175E-03 | -3.54E-03 | 1.381E-03 | -2.7E-04 | 2.2E-05 |
| 11 | 0 | 8.8018E-02 | -5.608E-02 | 1.5124E-02 | -2.46E-03 | 2.16E-04 | -7.4E-06 |
| 12 | 0 | -6.576E-02 | 1.1729E-02 | -6E-04 | -2.1E-05 | 3.46E-06 | -1.2E-07 |
| 13 | -11.1135 | -4.076E-02 | 6.544E-03 | -7.4E-04 | 7.7E-05 | -6.5E-06 | 2.39E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.276 | mm | 0.0171 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
