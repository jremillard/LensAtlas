# Miniature camera lens, 5 elements, 4.09 mm, f/2.4

- lens: US8885270B2/table-3
- source: US8885270B2
- example: TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: 2.4
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens
system, imaging optical device, and digital appliance". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.09 mm at f/2.4, with a half field of 34.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 34.5 degrees.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.949 | 0.538 | 1.54470 / 56.2 | element 1, asphere |
| 2 | -21.407 | -0.004 | air | asphere |
| 3 | infinity | 0.054 | air | stop |
| 4 | 2.864 | 0.28 | 1.63200 / 23.4 | element 2, asphere |
| 5 | 1.463 | 0.736 | air | asphere |
| 6 | 2.489 | 0.345 | 1.54470 / 56.2 | element 3, asphere |
| 7 | 2.580 | 0.379 | air | asphere |
| 8 | -5.438 | 0.724 | 1.54470 / 56.2 | element 4, asphere |
| 9 | -1.782 | 0.25 | air | asphere |
| 10 | 1.738 | 0.535 | 1.53050 / 55.7 | element 5, asphere |
| 11 | 0.991 | 0.817 | air | asphere |
| 12 | infinity | 0.145 | 1.51630 / 64.1 | filter or cover glass |
| 13 | infinity | 0.301648 | air |  |
| 14 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.25694 | -2.1741E-03 | -2.4708E-02 | 2.9221E-02 | -2.7185E-02 | 0 | 0 | 0 |
| 2 | 5.9165 | -4.1147E-02 | 1.5575E-01 | -2.1832E-01 | 8.8889E-02 | 0 | 0 | 0 |
| 4 | -18.964 | -3.0203E-02 | 1.9745E-01 | -2.3573E-01 | 9.5328E-02 | 2.3082E-03 | 0 | 0 |
| 5 | -4.3391 | 3.4655E-02 | 8.0831E-02 | -3.3235E-02 | -5.3639E-02 | 4.6311E-02 | 0 | 0 |
| 6 | -6.7503 | -2.94E-02 | 3.7572E-03 | 3.4474E-04 | -1.1997E-03 | -6.2985E-05 | 0 | 0 |
| 7 | -4.7028 | -2.5983E-02 | -8.705E-03 | 1.0541E-02 | -6.1926E-03 | 1.0508E-03 | 0 | 0 |
| 8 | -200 | -5.7196E-02 | 3.9909E-02 | -1.4143E-02 | 2.7279E-03 | -1.422E-04 | 0 | 0 |
| 9 | -2.0433 | -5.3943E-02 | 3.719E-02 | -1.6392E-02 | 1.074E-02 | -2.6841E-03 | 3.7312E-06 | 4.9116E-05 |
| 10 | -11.418 | -1.632E-01 | 6.5582E-02 | -1.0699E-02 | 3.4782E-04 | 9.1631E-05 | -7.3929E-06 | 0 |
| 11 | -4.3023 | -9.4709E-02 | 3.5974E-02 | -1.0185E-02 | 1.8927E-03 | -2.0107E-04 | 9.0241E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table gives no distance from the cover glass to the image. The 2.92 in its last row is the
  effective radius of that surface. The image plane is where the rays on the axis meet.
