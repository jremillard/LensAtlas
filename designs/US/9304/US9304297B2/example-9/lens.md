# Miniature camera lens, 6 elements, 2.06 mm

- lens: US9304297B2/example-9
- source: US9304297B2
- example: Example 9, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.06
- f_number: 2.8
- half_field_deg: 60.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 10 aspheric surfaces. The focal length is
2.06 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.46765 | 0.835 | 1.53013 / 63.84 | element 1 |
| 2 | -3.06059 | 0.07 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 2.47327 | 0.638 | 1.53385 / 53.84 | element 2, asphere |
| 5 | -1.01341 | 0.07 | air | asphere |
| 6 | -2.01945 | 0.26 | 1.60912 / 26.08 | element 3, asphere |
| 7 | 16.61093 | 0.447 | air | asphere |
| 8 | -0.95856 | 0.641 | 1.53101 / 63.81 | element 4, asphere |
| 9 | -0.56931 | 0.07 | air | asphere |
| 10 | -1.1437 | 0.26 | 1.62536 / 28.35 | element 5, asphere |
| 11 | -1.86431 | 0.07 | air | asphere |
| 12 | 1.98435 | 0.306 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 1.14536 | 0.453 | air | asphere |
| 14 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -27.929861 | -4.9392867E-02 | 4.8066832E-01 | -1.1980466E+00 | 1.2486178E+00 | -5.2976998E-01 | -1.9452913E+00 | 2.4186368E+00 |
| 5 | -0.03792725 | 1.334409E-01 | -1.2145719E-01 | 2.7668988E-01 | -5.7409266E-01 | -2.2806529E-01 | 1.8341882E-01 | -1.5906488E+00 |
| 6 | -5.9546371 | 2.1673862E-01 | -4.1089401E-01 | 1.9941712E-01 | -9.2723871E-01 | -3.8418479E-01 | 1.4429689E+00 | 4.5048826E-01 |
| 7 | -5.7961301 | 1.1567583E-01 | -2.8653673E-01 | 9.7550434E-01 | -2.8642991E+00 | 3.118966E+00 | -1.0189239E+00 | -1.208371E-01 |
| 8 | -1.13909266 | -3.6219756E-01 | 2.0750788E+00 | -7.2648847E+00 | 1.4741244E+01 | -1.4940518E+01 | 5.4082814E+00 | 2.3666169E+00 |
| 9 | -1.074331926 | -1.2627124E-01 | 1.4278331E+00 | -4.1399423E+00 | 5.729374E+00 | -3.4829536E+00 | -3.2579016E-01 | 1.4485185E+00 |
| 10 | -0.58066774 | 2.5130933E-01 | -1.2876215E-01 | -4.5260362E-02 | -2.2962672E-02 | -6.7424438E-03 | 5.479596E-03 | -2.9754595E-03 |
| 11 | -0.00000646000000004 | 3.1654786E-02 | -2.8487488E-03 | -3.3787899E-03 | -2.9957855E-03 | 5.7408087E-04 | 8.222133E-04 | 1.3888636E-03 |
| 12 | -0.32925821 | 1.0419846E-01 | -1.0091406E+00 | 1.1034758E+00 | -4.0216605E-01 | -1.4597421E-01 | 1.8610589E-01 | -6.1603809E-02 |
| 13 | -7.4283295 | 1.4493218E-01 | -4.6897451E-01 | 2.888298E-01 | 9.0084799E-02 | -2.1671379E-01 | 1.1977073E-01 | -3.0667761E-02 |

| surface | A10 |
|---|---|
| 4 | -2.8019615E+00 |
| 5 | 4.0249647E+00 |
| 6 | 7.7220193E-01 |
| 7 | 1.0980418E-01 |
| 8 | -1.865962E+00 |
| 9 | -4.0441052E-01 |
| 10 | -1.773765E-02 |
| 11 | 3.1758432E-03 |
| 12 | 6.8873513E-03 |
| 13 | 3.3514639E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.06 | mm | 0.00824 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.85 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
