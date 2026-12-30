# Miniature camera lens, 3 elements, 1.21 mm, f/0.98

- lens: US12449637B2/example-3
- source: US12449637B2
- example: Example 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.21
- f_number: 0.98
- half_field_deg: 45.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.21 mm at f/0.98, with a half field of
45.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 800 from surface 1.
- Stop: surface 3.
- F-number 0.98 (focal length divided by entrance pupil diameter).
- Half field: 45.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.788 | 0.248 | 1.64 / 22.47 | element 1, asphere |
| 2 | -0.902 | 0.253 | air | asphere |
| 3 | infinity | -0.043 | air | stop |
| 4 | 3.644 | 1.576 | 1.67 / 19.24 | element 2, asphere |
| 5 | -1.223 | 0.176 | air | asphere |
| 6 | 1.009 | 0.382 | 1.64 / 22.47 | element 3, asphere |
| 7 | 0.930 | 0.3 | air | asphere |
| 8 | infinity | 0.21 | 1.52 / 64.20 | filter or cover glass |
| 9 | infinity | 0.253 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.2858 | 4.6769E-01 | 1.7975E-01 | -2.1171E+00 | 4.6315E+00 | -5.1227E+00 | 2.8771E+00 | -6.4897E-01 |
| 2 | -5.1736 | 2.396E-01 | 7.6178E+00 | -4.7582E+01 | 1.5227E+02 | -2.6889E+02 | 2.4864E+02 | -9.359E+01 |
| 4 | 3.9165 | 3.3971E-01 | 1.972E+00 | -2.3E+01 | 8.9129E+01 | -1.793E+02 | 1.8356E+02 | -7.647E+01 |
| 5 | -0.41531 | -4.1272E-02 | -5.4701E-01 | 2.8648E+00 | -6.15E+00 | 6.7829E+00 | -3.7949E+00 | 8.4811E-01 |
| 6 | -16.841 | 6.5187E-01 | -2.4944E+00 | 3.9204E+00 | -4.9051E+00 | 7.1966E+00 | -8.6139E+00 | 4.0263E+00 |
| 7 | -0.36194 | -2.3201E-01 | -9.5043E-01 | 1.9239E+00 | -1.7797E+00 | 3.5947E-01 | 4.0042E-01 | -1.9571E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.21 | mm | 0.063 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (1.16 mm) can differ a little from the printed one.
- A8 of surface 4 is printed as 8.9129E+01, the same number as A10 below it. That is a misprint:
  with it the rays do not meet anywhere in the field. The value -2.3E+01 is not in the patent. It
  was found by tracing: only near it do the rays of the whole field meet, within 0.01 mm at full
  aperture, with the indices for 940 nm (1.620, 1.642 and 1.508), the design wavelength.
