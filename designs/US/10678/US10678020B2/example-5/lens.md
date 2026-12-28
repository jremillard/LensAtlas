# Miniature camera lens, 6 elements, 4.95 mm, f/2.3

- lens: US10678020B2/example-5
- source: US10678020B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.95
- f_number: 2.3
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.95 mm at f/2.3, with a half field of 18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4791 | 1.0054 | 1.544 / 55.86 | element 1, asphere |
| 2 | -5.2983 | 0.0927 | air | asphere |
| 3 | -18.2778 | 0.207 | 1.661 / 20.37 | element 2, stop, asphere |
| 4 | 2.9094 | 0.2657 | air | asphere |
| 5 | -12.4692 | 0.25 | 1.661 / 20.37 | element 3, asphere |
| 6 | -14.3329 | 0.7456 | air | asphere |
| 7 | -3.3439 | 0.2 | 1.544 / 55.86 | element 4, asphere |
| 8 | -180 | 0.3031 | air | asphere |
| 9 | 26.4563 | 0.3352 | 1.661 / 20.37 | element 5, asphere |
| 10 | -8.802 | 0.07 | air | asphere |
| 11 | -6.4244 | 0.3134 | 1.535 / 55.66 | element 6, asphere |
| 12 | 10.3528 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.17 |  |
| 14 | infinity | 0.4183 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.111225 | 3.28634E-02 | 8.942227E-03 | -1.313532E-02 | 1.956592E-02 | -1.903804E-02 | 9.796388E-03 | -2.522822E-03 |
| 2 | 2.086958 | 2.442899E-02 | 7.899165E-02 | -2.088425E-01 | 2.667493E-01 | -2.040631E-01 | 8.579791E-02 | -1.534673E-02 |
| 3 | 0 | 4.175104E-02 | 1.53348E-01 | -2.61536E-01 | -1.506498E-01 | 1.02326E+00 | -1.285722E+00 | 5.571249E-01 |
| 4 | 1.7632 | 9.113837E-02 | 2.021856E-01 | -3.241485E-01 | 2.87352E-01 | 3.537278E-01 | -1.209249E+00 | 9.229111E-01 |
| 5 | 0 | 7.199941E-02 | 3.142971E-02 | -7.123846E-03 | -1.273604E-01 | 7.865593E-02 | 0 | 0 |
| 6 | 0 | -3.966212E-04 | 1.607501E-02 | -9.007016E-02 | 2.857997E-02 | -1.082376E-02 | 0 | 0 |
| 7 | 6.468097 | -4.316073E-01 | 5.04146E-01 | -1.918754E-01 | -1.256212E-01 | -3.591276E-02 | 0 | 0 |
| 8 | 98.99756 | -4.466089E-01 | 6.093588E-01 | -8.41334E-02 | -2.020811E-01 | 6.612772E-02 | 0 | 0 |
| 9 | 0 | -1.352393E-01 | -3.437234E-01 | 7.96862E-01 | -9.441483E-01 | 6.207939E-01 | -1.669251E-01 | 0 |
| 10 | 46.16474 | -8.835633E-02 | -2.287806E-01 | 3.351658E-01 | -2.250045E-01 | 8.10313E-02 | -8.957964E-03 | 0 |
| 11 | 8.042867 | -3.746254E-01 | 4.629353E-01 | -2.540986E-01 | 7.46679E-02 | -9.28103E-03 | 0 | 0 |
| 12 | 45.24279 | -3.541534E-01 | 3.915224E-01 | -2.490896E-01 | 7.962751E-02 | -1.078389E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.95 | mm | 0.0198 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.86 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 18.0 deg | 1.66 | mm | 0.0332 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
