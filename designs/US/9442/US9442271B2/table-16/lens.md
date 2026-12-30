# Miniature camera lens, 5 elements, 4.4835 mm

- lens: US9442271B2/table-16
- source: US9442271B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4835
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens unit".
It has 5 elements and 10 aspheric surfaces. The focal length is 4.4835 mm, with a half field of 29
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 29 degrees.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.640 | 0.682 | 1.534 / 56.2 | element 1, asphere |
| 2 | -8.234 | 0.05 | air | asphere |
| 3 | infinity | 0.055 | air | stop |
| 4 | -14.096 | 0.4 | 1.614 / 25.6 | element 2, asphere |
| 5 | 3.533 | 0.41 | air | asphere |
| 6 | 7.118 | 0.4 | 1.534 / 56.2 | element 3, asphere |
| 7 | 6.161 | 0.305 | air | asphere |
| 8 | -4.614 | 0.887 | 1.614 / 25.6 | element 4, asphere |
| 9 | -5.352 | 0.05 | air | asphere |
| 10 | 1.699 | 0.661 | 1.534 / 56.2 | element 5, asphere |
| 11 | 1.375 | 0.3 | air | asphere |
| 12 | 0.300 | 0.911528 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.0483 | 1.2631E-02 | -1.9755E-02 | 1.2597E-02 | -3.5973E-02 | 0 | 0 |
| 2 | 14.112 | -3.7416E-03 | -8.0282E-03 | -4.5471E-02 | 1.3632E-02 | 0 | 0 |
| 4 | 0 | 5.3665E-02 | 3.6551E-02 | -5.7784E-02 | 4.5325E-02 | 0 | 0 |
| 5 | 9.0247 | 2.0475E-02 | 6.7807E-02 | -7.465E-02 | 6.1686E-02 | 3E+00 | 0 |
| 6 | 0 | -1.2193E-01 | -2.2005E-02 | 7.3917E-02 | -6.2284E-02 | 0 | 0 |
| 7 | 0 | -5.6702E-02 | -9.5211E-02 | 7.3606E-02 | -2.2625E-02 | 4E+00 | 0 |
| 8 | -121.95 | 1.3333E-02 | -5.0139E-02 | -5.1072E-02 | 4.4143E-02 | -1.0953E-02 | 0 |
| 9 | -65.026 | 2.5074E-02 | -3.3943E-02 | 7.9627E-03 | -6.5855E-04 | 2.9345E-06 | 5E+00 |
| 10 | -4.4012 | -8.0562E-02 | 2.0923E-02 | -3.9704E-03 | 4.8088E-04 | -2.4947E-05 | 0 |
| 11 | -4.8353 | -5.0673E-02 | 1.0074E-02 | -1.6464E-03 | 1.3496E-04 | -4.7044E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4835 | mm | 0.0179 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 1.517 for the last distance. There the rays do not meet: they come together
  0.9115 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11.
