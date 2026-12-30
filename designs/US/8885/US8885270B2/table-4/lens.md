# Miniature camera lens, 5 elements, 3.68 mm, f/2.45

- lens: US8885270B2/table-4
- source: US8885270B2
- example: TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 2.45
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens
system, imaging optical device, and digital appliance". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.68 mm at f/2.45, with a half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.551 | 0.433 | 1.54470 / 56.2 | element 1, asphere |
| 2 | 48.237 | 0.048 | air | asphere |
| 3 | infinity | 0.002 | air | stop |
| 4 | 2.606 | 0.183 | 1.63200 / 23.4 | element 2, asphere |
| 5 | 1.411 | 0.792 | air | asphere |
| 6 | 5.418 | 0.325 | 1.58300 / 30.0 | element 3, asphere |
| 7 | 2.920 | 0.117 | air | asphere |
| 8 | -232.117 | 0.883 | 1.54470 / 56.2 | element 4, asphere |
| 9 | -1.563 | 0.552 | air | asphere |
| 10 | 2.244 | 0.43 | 1.53050 / 55.7 | element 5, asphere |
| 11 | 0.977 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.51630 / 64.1 | filter or cover glass |
| 13 | infinity | 0.290622 | air |  |
| 14 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.41415 | -3.7689E-03 | 1.7668E-02 | -2.3233E-02 | 3.342E-03 | 4.5468E-02 | 0 |
| 2 | 50 | 5.6716E-02 | -2.3292E-02 | 2.1713E-02 | -1.5444E-02 | 6.4215E-02 | 0 |
| 4 | -11.747 | 5.9161E-03 | 3.8159E-02 | -4.5582E-02 | 2.4607E-03 | 1.7962E-02 | 0 |
| 5 | -3.9137 | 5.0498E-02 | 8.4768E-02 | -6.1733E-02 | -4.4361E-03 | 5.9071E-02 | 0 |
| 6 | 8.009 | -1.3885E-01 | 1.7173E-02 | -1.2066E-02 | 1.3749E-02 | -1.251E-02 | 0 |
| 7 | -14.055 | -5.9943E-02 | -2.5211E-03 | 4.8573E-03 | -2.5635E-03 | -5.3913E-05 | 0 |
| 8 | 9443.5 | -2.6923E-02 | -6.9462E-03 | 5.588E-03 | 2.0439E-03 | -6.577E-04 | 0 |
| 9 | -2.1964 | -6.871E-02 | 3.903E-02 | -3.438E-02 | 1.8717E-02 | -2.9798E-03 | 2.3194E-05 |
| 10 | -26.589 | -1.8864E-01 | 7.5124E-02 | -1.0881E-02 | -2.0196E-04 | 2.1077E-04 | -1.5301E-05 |
| 11 | -4.8047 | -9.1556E-02 | 3.6408E-02 | -1.0524E-02 | 1.9471E-03 | -1.9775E-04 | 8.2707E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table gives no distance from the cover glass to the image. The 2.84 in its last row is the
  effective radius of that surface. The image plane is where the rays on the axis meet.
