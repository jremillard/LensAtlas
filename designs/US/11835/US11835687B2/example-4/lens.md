# Miniature camera lens, 6 elements, 4.22 mm, f/1.8

- lens: US11835687B2/example-4
- source: US11835687B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 1.8
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 4.22 mm at f/1.8, with a half field of 39.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36344 | air | stop |
| 2 | 2.0347550000 | 0.545098 | 1.544503 / 55.98 | element 1, asphere |
| 3 | 11.2138000000 | 0.182421 | air | asphere |
| 4 | 6.9309270000 | 0.2 | 1.661172 / 20.37 | element 2, asphere |
| 5 | 2.6316250000 | 0.198902 | air | asphere |
| 6 | 3.8493850000 | 0.3 | 1.661172 / 20.37 | element 3, asphere |
| 7 | 3.7299804000 | 0.100421 | air | asphere |
| 8 | 5.0948590000 | 0.459617 | 1.544503 / 55.98 | element 4, asphere |
| 9 | -12.5224200000 | 0.778235 | air | asphere |
| 10 | 17.2617100000 | 0.763362 | 1.544503 / 55.98 | element 5, asphere |
| 11 | -3.2813960000 | 0.275756 | air | asphere |
| 12 | 3.2911550000 | 0.468915 | 1.534809 / 55.66 | element 6, asphere |
| 13 | 1.0505560000 | 0.5 | air | asphere |
| 14 | infinity | 0.15 | 1.516798 / 64.20 | filter or cover glass |
| 15 | infinity | 0.383663 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.268028E-03 | 3.69762E-02 | -7.700035E-02 | 9.599336E-02 | -7.559051E-02 | 3.792653E-02 | -8.782116E-03 |
| 3 | 0 | -3.235915E-02 | 2.415139E-04 | 5.269053E-02 | -8.022825E-02 | 7.606789E-02 | -3.816119E-02 | 6.185547E-03 |
| 4 | 0 | -1.996512E-01 | 2.388609E-01 | -2.326413E-01 | 2.651867E-01 | -2.304539E-01 | 1.042484E-01 | -1.939389E-02 |
| 5 | 0 | -1.919046E-01 | 1.903164E-01 | -1.438226E-01 | 7.277443E-02 | -2.439452E-02 | 3.254213E-03 | -1.540762E-03 |
| 6 | 0 | -4.503074E-02 | -2.267729E-02 | -2.806062E-02 | -7.649227E-02 | 1.435974E-01 | -9.576872E-02 | 2.379355E-02 |
| 7 | 0 | -9.35742E-02 | 1.200782E-01 | -2.471575E-01 | 2.016857E-01 | -6.791631E-02 | 3.869233E-03 | 8.767168E-04 |
| 8 | 0 | -1.492243E-01 | 8.852282E-02 | -1.066496E-02 | -8.557217E-02 | 1.531813E-01 | -9.255481E-02 | 0 |
| 9 | 83.38731 | -1.090335E-01 | 1.291266E-01 | -2.054398E-01 | 1.865652E-01 | -6.547987E-02 | 4.712124E-03 | 0 |
| 10 | 0 | 4.671484E-02 | -9.797209E-02 | 6.263808E-02 | -2.83167E-02 | 8.35518E-03 | -1.23983E-03 | 0 |
| 11 | 0 | 9.19204E-02 | -9.883991E-02 | 4.109957E-02 | -1.018395E-02 | 1.615395E-03 | 4.925847E-05 | 0 |
| 12 | 1.507117 | -3.29691E-01 | 1.375135E-01 | -6.035826E-02 | 1.82674E-02 | -2.116929E-03 | 0 | 0 |
| 13 | -3.949105 | -1.627701E-01 | 9.166222E-02 | -3.435914E-02 | 8.031753E-03 | -1.125886E-03 | 8.628685E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 4.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Field: the patent also prints the image height 3.53 mm.
