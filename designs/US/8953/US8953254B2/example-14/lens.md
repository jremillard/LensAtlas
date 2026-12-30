# Miniature camera lens, 6 elements, 1.2 mm, f/2

- lens: US8953254B2/example-14
- source: US8953254B2
- example: Example 14, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2
- f_number: 2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Image pickup lens and image pickup
unit". It has 6 elements and 12 aspheric surfaces. The focal length is 1.2 mm at f/2, with a half
field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.082 behind surface 1, as printed in the patent.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.478 | 0.223 | 1.535 / 56.3 | element 1, asphere |
| 2 | 33.487 | 0.02 | air | asphere |
| 3 | -8.266 | 0.079 | 1.636 / 23.8 | element 2, asphere |
| 4 | 1.256 | 0.106 | air | asphere |
| 5 | 1.327 | 0.121 | 1.535 / 56.3 | element 3, asphere |
| 6 | 2.072 | 0.077 | air | asphere |
| 7 | -1.218 | 0.099 | 1.636 / 23.8 | element 4, asphere |
| 8 | -1.638 | 0.074 | air | asphere |
| 9 | 2.768 | 0.131 | 1.535 / 56.3 | element 5, asphere |
| 10 | 6.329 | 0.045 | air | asphere |
| 11 | 0.422 | 0.186 | 1.535 / 56.3 | element 6, asphere |
| 12 | 0.301 | 0.124 | air | asphere |
| 13 | infinity | 0.027 | 1.518 / 64.1 | filter or cover glass |
| 14 | infinity | 0.151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.19837 | 0 | -4.9132E-01 | 0 | -8.943E-01 | 0 | -2.2816E+00 | 0 | -1.3563E+03 | 0 | -2.6723E+03 | 2.3675E+05 | -2.1566E+06 |
| 2 | 10 | 0 | -3.0435E+00 | 0 | 7.7673E+01 | 0 | -1.2644E+03 | 0 | 2.5304E+03 | 0 | 5.3038E+04 | -3.744E+05 | 6.1879E+05 |
| 3 | 10 | 1.288E-03 | -1.2102E+00 | -3.0286E+01 | 4.7385E+02 | -2.0733E+03 | 4.6584E+03 | -9.9693E+03 | 1.4429E+04 | 0 | 0 | 0 | 0 |
| 4 | 0.80563 | 2.8821E-01 | -5.171E+00 | 3.3561E+01 | 1.1792E+00 | -1.1024E+02 | -1.107E+02 | -1.0655E+03 | 5.881E+03 | 0 | 0 | 0 | 0 |
| 5 | 0 | -5.7905E-01 | 2.3525E+00 | -3.3534E+01 | 8.2915E+01 | 1.4912E+01 | -2.6216E+02 | -4.8387E+02 | 1.2653E+03 | 0 | 0 | 0 | 0 |
| 6 | 10.279 | -1.426E-01 | -5.204E+00 | 1.9446E+01 | -2.7764E+01 | -1.219E+02 | 2.1854E+02 | 1.1266E+03 | -2.6591E+03 | 0 | 0 | 0 | 0 |
| 7 | 0 | -1.4238E+00 | 6.2458E-01 | -1.582E+01 | 1.3334E+02 | 7.6757E+01 | -2.5375E+03 | 7.6827E+03 | -7.8741E+03 | 0 | 0 | 0 | 0 |
| 8 | 10 | -5.3214E-01 | -9.5072E+00 | 3.6577E+01 | -3.0523E+01 | -1.5429E+01 | 5.5758E+01 | -1.7532E+01 | -3.4706E+01 | 0 | 0 | 0 | 0 |
| 9 | 10.249 | 6.9918E-01 | 3.8789E+00 | -1.9715E+01 | -2.3611E+00 | 1.2132E+02 | -1.9089E+02 | -1.8788E+02 | 1.1327E+02 | 1.3734E+03 | -1.4328E+03 | 0 | 0 |
| 10 | 0 | -9.1388E-01 | 1.104E+01 | -1.3792E+01 | -2.984E+01 | 2.9165E+01 | 4.6843E+01 | 2.0327E+01 | -3.6439E+01 | -1.9132E+02 | 1.6758E+02 | 0 | 0 |
| 11 | -12 | 0 | -4.0942E+00 | 0 | 1.4991E+01 | 0 | -1.6541E+01 | 0 | -8.2848E+00 | 0 | 1.5871E+01 | 9.5813E-01 | 0 |
| 12 | -4.4287 | -5.9503E-01 | -3.0076E+00 | 9.1644E+00 | -9.5689E+00 | 9.516E-01 | -4.7568E+00 | 1.6317E+01 | -2.8969E+00 | -1.2154E+01 | 5.3503E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.0739 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- In the last row of the aspheric table A8 of surface 12 was missing here and A9 had its value. With
  both terms the rays at 30 degrees meet within 1 micrometer instead of about 60.
