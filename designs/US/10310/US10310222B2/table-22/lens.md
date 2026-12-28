# Miniature camera lens, 6 elements, 4.4 mm, f/1.8

- lens: US10310222B2/table-22
- source: US10310222B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 1.8
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Apple, Inc. from the patent "Imaging lens system". It has 6 elements and
12 aspheric surfaces. The focal length is 4.4 mm at f/1.8, with a half field of 38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3375 | air |  |
| 2 | infinity | -0.3375 | air | stop |
| 3 | 2.3459 | 0.6195 | 1.545 / 56 | element 1, asphere |
| 4 | 7.2284 | 0.2541 | air | asphere |
| 5 | 3.7977 | 0.2531 | 1.64 / 23.5 | element 2, asphere |
| 6 | 1.8829 | 0.1579 | air | asphere |
| 7 | 3.555 | 0.6792 | 1.545 / 56 | element 3, asphere |
| 8 | -26.8468 | 0.5691 | air | asphere |
| 9 | -11.042 | 0.4104 | 1.545 / 56 | element 4, asphere |
| 10 | 7.1303 | 0.1084 | air | asphere |
| 11 | 1.4654 | 0.5245 | 1.545 / 56 | element 5, asphere |
| 12 | 3.9574 | 0.6151 | air | asphere |
| 13 | 2.0521 | 0.4601 | 1.545 / 56 | element 6, asphere |
| 14 | 1.1763 | 0.3087 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | -0.001256 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.06226E-03 | 7.06466E-03 | -4.66079E-03 | 1.44582E-03 | 1.18841E-03 | -6.83263E-04 | 0 |
| 4 | 0 | -3.61474E-02 | 2.67307E-02 | -2.19697E-03 | -1.70717E-02 | 1.39853E-02 | -4.46254E-03 | 0 |
| 5 | 0 | -2.25413E-01 | 1.8365E-01 | -1.03653E-01 | 2.26831E-02 | 5.39126E-03 | -4.16224E-03 | 0 |
| 6 | 0 | -2.45604E-01 | 1.98582E-01 | -1.35435E-01 | 5.49646E-02 | -1.12228E-02 | 5.6164E-04 | 0 |
| 7 | 0 | -2.85389E-02 | -2.98749E-02 | 4.89028E-02 | -5.38289E-02 | 2.68919E-02 | -4.78723E-03 | 0 |
| 8 | 0 | -1.13736E-02 | 5.8615E-03 | -1.80924E-02 | 8.78509E-03 | -2.77471E-03 | 5.14349E-04 | 0 |
| 9 | 0 | -6.26081E-02 | 8.14163E-02 | -8.24328E-02 | 5.30866E-02 | -1.77754E-02 | 2.44278E-03 | 8.97803E-05 |
| 10 | 0 | -3.3196E-01 | 2.76593E-01 | -1.74253E-01 | 7.62924E-02 | -1.86491E-02 | 2.40198E-03 | -2.45692E-04 |
| 11 | -1 | -1.38066E-01 | 8.11898E-02 | -6.66585E-02 | 2.35452E-02 | -4.49376E-04 | -1.86238E-03 | 4.37935E-04 |
| 12 | 0 | 1.48447E-01 | -1.36567E-01 | 4.22347E-02 | -2.0971E-03 | -2.66664E-03 | 9.02182E-04 | -1.33672E-04 |
| 13 | -1 | -2.57283E-01 | 6.62976E-02 | 3.32949E-02 | -3.83968E-02 | 1.58963E-02 | -3.54139E-03 | 4.46148E-04 |
| 14 | -1 | -3.23139E-01 | 1.75111E-01 | -7.37215E-02 | 2.2127E-02 | -4.65544E-03 | 6.72277E-04 | -6.29814E-05 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -4.93506E-05 | 0 |
| 10 | 2.67785E-05 | 0 |
| 11 | -3.0259E-05 | 0 |
| 12 | 9.61698E-06 | -2.63847E-07 |
| 13 | -2.99026E-05 | 8.28153E-07 |
| 14 | 3.41149E-06 | -8.04407E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
