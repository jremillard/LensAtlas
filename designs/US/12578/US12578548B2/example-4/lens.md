# Wide-angle lens, 6 elements, 1.25 mm, f/2

- lens: US12578548B2/example-4
- source: US12578548B2
- example: Example 4, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.25
- f_number: 2
- half_field_deg: 96
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by an unnamed owner from the patent "Optical lens assembly and photographing
module". It has 6 elements and 8 aspheric surfaces. The focal length is 1.25 mm at f/2, with a half
field of 96 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 96 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.549 | 0.7 | 1.73 / 54.7 | element 1 |
| 2 | 2.433 | 1.414 | air |  |
| 3 | 2.892 | 0.55 | 1.54 / 56.0 | element 2, asphere |
| 4 | 0.931 | 1.06 | air | asphere |
| 5 | 56.378 | 0.918 | 1.96 / 17.5 | element 3 |
| 6 | -5.237 | 0.589 | air |  |
| 7 | infinity | 0.081 | air | stop |
| 8 | 5.401 | 1.421 | 1.54 / 56.0 | element 4, asphere |
| 9 | -2.209 | 0.032 | air | asphere |
| 10 | -10.072 | 0.4 | 1.68 / 18.2 | element 5, asphere |
| 11 | 1.959 | 0.243 | air | asphere |
| 12 | 1.728 | 2.133 | 1.54 / 56.0 | element 6, asphere |
| 13 | -2.632 | 0.63 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 1 | air |  |
| 16 | infinity | 0.4 | 1.52 / 64.2 | filter or cover glass |
| 17 | infinity | 0.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -11.465 | -4.9716E-03 | -1.3752E-02 | 6.8893E-03 | -2.0441E-06 | -1.2993E-03 | 5.8492E-04 | -1.2326E-04 | 1.3046E-05 | -5.5682E-07 |
| 4 | -1.3085 | 4.4224E-03 | 1.5159E-01 | -4.888E-01 | 9.4618E-01 | -1.1566E+00 | 9.2761E-01 | -4.7866E-01 | 1.4455E-01 | -1.9373E-02 |
| 8 | 0.53548 | 1.0548E-02 | 5.2425E-03 | -1.4553E-01 | 1.0809E+00 | -4.6988E+00 | 1.1793E+01 | -1.6901E+01 | 1.275E+01 | -3.9063E+00 |
| 9 | 0.8051 | 2.0999E-01 | -1.7264E+00 | 5.6407E+00 | -1.1616E+01 | 1.5838E+01 | -1.4278E+01 | 8.1885E+00 | -2.7107E+00 | 3.9589E-01 |
| 10 | 38.008 | 4.7614E-02 | -1.2536E+00 | 3.9877E+00 | -7.6575E+00 | 9.4403E+00 | -7.4496E+00 | 3.5693E+00 | -9.1632E-01 | 9.2458E-02 |
| 11 | -18.3 | 2.6766E-02 | -2.2342E-01 | 5.3191E-01 | -7.6515E-01 | 7.1305E-01 | -4.3237E-01 | 1.6376E-01 | -3.4851E-02 | 3.1528E-03 |
| 12 | -7.6685 | -6.3759E-03 | 6.7901E-03 | -1.0052E-03 | -3.7406E-03 | 4.0951E-03 | -2.2074E-03 | 6.6037E-04 | -1.0138E-04 | 6.1153E-06 |
| 13 | 0.32716 | 7.2078E-03 | -2.8498E-04 | 9.4986E-05 | 1.5807E-03 | -1.6259E-03 | 8.5981E-04 | -2.5405E-04 | 3.9283E-05 | -2.4464E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.25 | mm | 0.0288 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.0
  the focal length is 1.254 mm and the rays meet; with the printed ones it is 1.273 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 0.5 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
