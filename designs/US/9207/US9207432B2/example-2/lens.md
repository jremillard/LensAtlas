# Miniature camera lens, 5 elements, 4.017 mm

- lens: US9207432B2/example-2
- source: US9207432B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.017
- f_number: 2.4
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.017 mm.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.22514 | 0.662 | 1.544 / 55.9 | element 1, asphere |
| 2 | 31.25884 | 0.02 | air | asphere |
| 3 | infinity | 0.042 | air | stop |
| 4 | -15.62502 | 0.25 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.12699 | 0.28 | air | asphere |
| 6 | -9.99926 | 0.3 | 1.632 / 23.4 | element 3, asphere |
| 7 | -6.99542 | 0.58 | air | asphere |
| 8 | -2.06145 | 0.423 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.1542 | 0.25 | air | asphere |
| 10 | -6.93092 | 0.526 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.80495 | 0.3 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.437 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.2425414 | 2.8123464E-01 | -1.8402663E-01 | 2.6310035E-01 | -3.0980938E-01 | 2.9838432E-01 | -1.4641405E-01 |
| 2 | -20.999991 | 3.0173843E-02 | -5.6907025E-02 | 3.3416586E-01 | -7.2243427E-01 | 4.8766661E-01 | -3.1787555E-02 |
| 4 | -20.999999 | 8.8527938E-02 | 8.8532019E-02 | -3.0132871E-01 | 5.7766007E-01 | -7.8639365E-01 | 5.8313067E-01 |
| 5 | 9.000009 | 3.9010611E-02 | 5.6149643E-01 | -2.7219392E+00 | 7.7385197E+00 | -1.1525123E+01 | 7.5326775E+00 |
| 6 | -20.9863 | -1.087011E-01 | -2.4386153E-01 | 5.8549849E-01 | -2.0537737E+00 | 3.8132723E+00 | -3.1323672E+00 |
| 7 | 8.9999996 | -3.0962616E-02 | -2.4417848E-01 | 4.8493693E-01 | -6.4146476E-01 | 4.3420354E-01 | -8.175923E-02 |
| 8 | 1.599395 | 3.9554427E-02 | 8.5040992E-02 | -6.1776262E-01 | 8.7835709E-01 | -5.4496566E-01 | 1.3571558E-01 |
| 9 | -5.9777649 | -2.0224009E-01 | 3.3013704E-01 | -5.1474686E-01 | 4.1524864E-01 | -1.5402933E-01 | 2.1279338E-02 |
| 10 | -21.000009 | -1.004043E-01 | 3.1256464E-02 | 4.4682077E-03 | -3.6222591E-03 | 6.3839177E-04 | -3.8115222E-05 |
| 11 | -16.617535 | -7.4387761E-02 | 2.2728331E-02 | -6.206022E-03 | 7.8740951E-04 | -3.0066998E-05 | -1.7660801E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.017 | mm | 0.0161 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.901 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
