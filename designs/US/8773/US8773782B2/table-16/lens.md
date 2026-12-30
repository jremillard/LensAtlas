# Miniature camera lens, 6 elements, 4.36 mm, f/2.45

- lens: US8773782B2/table-16
- source: US8773782B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.36
- f_number: 2.45
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly with filter
member for image taking". It has 6 elements and 10 aspheric surfaces. The focal length is 4.36 mm at
f/2.45, with a half field of 33.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.45 (focal length divided by entrance pupil diameter).
- Half field: 33.1 degrees.
- Image: surface 16, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.527 / 64.2 | element 1 |
| 2 | infinity | 0.3 | air |  |
| 3 | infinity | -0.23 | air | stop |
| 4 | 1.642070 | 0.775 | 1.544 / 55.9 | element 2, asphere |
| 5 | -13.746800 | 0.068 | air | asphere |
| 6 | 100.000000 | 0.262 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.868090 | 0.484 | air | asphere |
| 8 | -14.912000 | 0.306 | 1.634 / 23.8 | element 4, asphere |
| 9 | -27.094000 | 0.278 | air | asphere |
| 10 | -2.746930 | 0.945 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.867770 | 0.277 | air | asphere |
| 12 | -4.612100 | 0.365 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.394850 | 0.5 | air | asphere |
| 14 | infinity | 0.891 | air |  |
| 15 | infinity | 0.010963 | air |  |
| 16 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -7.37794 | 2.02964E-01 | -1.82197E-01 | 1.40829E-01 | -2.95269E-02 | -5.75372E-02 | 2.10345E-02 |
| 5 | 32.4959 | -2.15843E-02 | 5.47852E-02 | -2.01289E-01 | 2.84783E-01 | -2.67407E-01 | 7.69446E-02 |
| 6 | -90 | -1.81672E-02 | 1.88546E-02 | 2.3133E-01 | -6.5778E-01 | 6.83637E-01 | -2.84876E-01 |
| 7 | 3.58896 | -3.37616E-02 | 4.3022E-02 | 1.37918E-01 | -3.47932E-01 | 3.36467E-01 | -1.167E-01 |
| 8 | -90 | -1.66744E-01 | -1.66738E-01 | 2.42464E-01 | -2.15533E-01 | 9.34803E-02 | 0 |
| 9 | -90 | -1.053E-01 | -1.01983E-01 | 1.16308E-01 | -4.83787E-02 | 1.6093E-02 | 0 |
| 10 | 3.00717 | 2.43484E-03 | 8.28282E-02 | -1.73314E-01 | 1.96304E-01 | -9.58341E-02 | 1.78418E-02 |
| 11 | -3.40417 | -1.16275E-01 | 1.13406E-01 | -8.72395E-02 | 4.33763E-02 | -9.72933E-03 | 6.55676E-04 |
| 12 | -88.821 | -1.9091E-02 | -2.0324E-02 | 8.46071E-03 | -5.69618E-04 | -1.18095E-04 | 1.41063E-05 |
| 13 | -10.3637 | -5.33233E-02 | 1.1797E-02 | -3.90282E-03 | 9.49146E-04 | -1.32178E-04 | 8.07987E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.36 | mm | 0.0174 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 587.6 for the last distance. There the rays do not meet: they come together 0.011
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
