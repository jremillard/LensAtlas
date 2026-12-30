# Wide-angle lens, 6 elements, 1.216 mm, f/2.03

- lens: US10838178B2/table-17
- source: US10838178B2
- example: Table 9-1, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.216
- f_number: 2.03
- half_field_deg: 88
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.216 mm at f/2.03, with a half field of 88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.03 (focal length divided by entrance pupil diameter).
- Half field: 88 degrees.
- Image: surface 16, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.569 | 1.3 | 1.589 / 61.3 | element 1 |
| 2 | 3.650 | 2.15 | air |  |
| 3 | 98.624 | 0.7 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.338 | 1.351 | air | asphere |
| 5 | -27278.203 | 1.1 | 1.64 / 23.5 | element 3, asphere |
| 6 | -2.518 | 0.6 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 7.814 | 1 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.547 | 0.1 | air | asphere |
| 10 | -2.822 | 0.6 | 1.64 / 23.5 | element 5, asphere |
| 11 | 1.833 | 0.1 | air | asphere |
| 12 | 2.382 | 1.72 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.766 | 1.408 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.322832 | air |  |
| 16 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.0692E-02 | -6.0533E-03 | 1.0291E-03 | -5.7869E-05 | 0 |
| 4 | -0.31979 | -7.7877E-03 | 4.3438E-02 | -4.8994E-02 | 1.0893E-02 | 0 |
| 5 | 0 | -1.4406E-02 | 7.701E-03 | -2.4962E-02 | 9.0226E-03 | 0 |
| 6 | 0 | 1.5956E-02 | -1.3966E-02 | 1.9556E-03 | 1.1704E-03 | 0 |
| 8 | 0 | 5.2317E-02 | -1.3799E-03 | -2.5696E-02 | 1.8067E-02 | 0 |
| 9 | 0 | 7.1073E-02 | 3.0487E-02 | -8.6434E-02 | 4.9762E-02 | 0 |
| 10 | 0 | -1.2261E-01 | 8.0645E-02 | -8.3711E-02 | 3.2647E-02 | 0 |
| 11 | 0 | -1.7487E-01 | 9.0688E-02 | -2.8629E-02 | 2.4117E-03 | 0 |
| 12 | 0 | -7.0154E-02 | 1.3374E-02 | 1.5503E-03 | -7.9554E-04 | 0 |
| 13 | -0.45102 | 1.5063E-02 | -2.1784E-03 | 2.9109E-03 | -2.2937E-03 | 5.8972E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.216 | mm | 0.00869 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A8 of surface 6 is 1.9556E-03, the patent text has 1.9556E-01. Only so do the
  rays of the whole field meet (blur 1699 before, 13 micrometers after, summed over five field
  angles).
- Misprint corrected: A8 of surface 8 is -2.5696E-02, the patent text has -2.5696E-01. Only so do
  the rays of the whole field meet (blur 1699 before, 13 micrometers after, summed over five field
  angles).
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.3 for the last distance. There the rays do not meet: they come together 0.3228
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- Rays in the inner 85 percent of the aperture meet within 1.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
