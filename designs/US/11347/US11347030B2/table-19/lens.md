# Miniature camera lens, 7 elements, 3.797 mm, f/1.7

- lens: US11347030B2/table-19
- source: US11347030B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.797
- f_number: 1.7
- half_field_deg: 43.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Apple Inc. from the patent "Imaging lens system". It has 7 elements and
14 aspheric surfaces. The focal length is 3.797 mm at f/1.7, with a half field of 43.25 degrees.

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
- Half field: 43.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.588 | 0.358 | 1.545 / 56 | element 1, asphere |
| 2 | 8.847 | -0.06 | air | asphere |
| 3 | infinity | 0.12 | air | stop |
| 4 | 11.245 | 0.507 | 1.545 / 56 | element 2, asphere |
| 5 | -4.916 | 0.05 | air | asphere |
| 6 | 3.509 | 0.27 | 1.661 / 20.4 | element 3, asphere |
| 7 | 2.301 | 0.424 | air | asphere |
| 8 | -74.141 | 0.621 | 1.545 / 56 | element 4, asphere |
| 9 | -3.772 | 0.226 | air | asphere |
| 10 | -1.558 | 0.3 | 1.661 / 20.4 | element 5, asphere |
| 11 | -2.295 | 0.05 | air | asphere |
| 12 | 2.078 | 0.514 | 1.545 / 56 | element 6, asphere |
| 13 | 2.96 | 0.384 | air | asphere |
| 14 | 1.506 | 0.532 | 1.545 / 56 | element 7, asphere |
| 15 | 1.119 | 0.362 | air | asphere |
| 16 | infinity | 0.15 | 1.517 / 64.2 |  |
| 17 | infinity | 0.65 | air |  |
| 18 | infinity | -0.046088 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.87139E-02 | -2.65343E-03 | -4.15509E-02 | 3.10852E-02 | -6.08135E-03 | 0 | 0 |
| 2 | 0 | -1.41063E-01 | 5.47312E-03 | 5.3552E-02 | -3.69744E-02 | 8.63873E-03 | 0 | 0 |
| 4 | 0 | -5.76515E-02 | 5.10669E-03 | 7.87667E-02 | -6.66509E-02 | 2.077E-02 | -3.50562E-03 | 0 |
| 5 | 0 | 1.11166E-02 | -2.5487E-02 | 4.34636E-03 | 1.58538E-03 | -3.04491E-03 | 4.45543E-05 | 0 |
| 6 | 0 | -1.10115E-01 | 1.44245E-02 | -1.44747E-02 | 1.15125E-02 | -3.23143E-03 | -1.80795E-03 | 0 |
| 7 | 0 | -1.23015E-01 | 2.32806E-02 | -2.0068E-02 | 1.80039E-02 | -1.3886E-02 | 3.46148E-03 | 0 |
| 8 | 0 | -1.90886E-02 | -4.14665E-03 | -4.68787E-03 | -6.0942E-03 | 3.6879E-03 | 6.26946E-05 | 0 |
| 9 | 0 | -9.18985E-02 | 9.37935E-02 | -1.0703E-01 | 8.13471E-02 | -3.68387E-02 | 6.62134E-03 | 0 |
| 10 | 0 | -1.0695E-01 | 4.08189E-01 | -5.87411E-01 | 5.2204E-01 | -2.61898E-01 | 6.6513E-02 | -6.47441E-03 |
| 11 | 0 | -1.16537E-01 | 1.99673E-01 | -2.22056E-01 | 1.65449E-01 | -6.96212E-02 | 1.47542E-02 | -1.14956E-03 |
| 12 | 0 | 1.51213E-02 | -1.1147E-01 | 7.74218E-02 | -4.36571E-02 | 1.62368E-02 | -3.48295E-03 | 3.14821E-04 |
| 13 | 0 | 1.04536E-01 | -1.22501E-01 | 5.20529E-02 | -1.32314E-02 | 1.9678E-03 | -1.52875E-04 | 4.62834E-06 |
| 14 | -1 | -2.77492E-01 | 9.44416E-02 | -1.85059E-02 | 2.30288E-03 | -1.82048E-04 | 8.52448E-06 | -1.85072E-07 |
| 15 | -1 | -2.99036E-01 | 1.38233E-01 | -4.91065E-02 | 1.18103E-02 | -1.78576E-03 | 1.61024E-04 | -7.88048E-06 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | 0 |
| 14 | 0 |
| 15 | 1.6065E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.797 | mm | 0.0152 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
