# Miniature camera lens, 5 elements, 4.254 mm

- lens: US9256053B2/example-1
- source: US9256053B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.254
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.254
mm.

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
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.25123 | 0.49 | 1.5434 / 56.04 | element 1, asphere |
| 2 | -85.9148 | 0.091 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | -23.50704 | 0.273 | 1.63551 / 23.9 | element 2, asphere |
| 5 | 2.92397 | 0.349 | air | asphere |
| 6 | -2.76774 | 0.406 | 1.63551 / 23.9 | element 3, asphere |
| 7 | -2.99031 | 0.561 | air | asphere |
| 8 | -1.42223 | 0.2 | 1.5434 / 56.04 | element 4, asphere |
| 9 | -1.01454 | 0.594 | air | asphere |
| 10 | 14.88108 | 0.2 | 1.5434 / 56.04 | element 5, asphere |
| 11 | 1.67926 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.462 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.5265501 | 2.9190562E-01 | -1.8762778E-01 | 1.4614789E-01 | 6.2258698E-03 | -4.7411334E-02 | -1.5296803E-02 |
| 2 | 10.000009 | 1.3143486E-02 | 5.5103579E-02 | -1.5456611E-01 | 2.9475952E-01 | -3.3351121E-01 | 1.4510419E-01 |
| 4 | -10.000009 | 6.5247669E-02 | 3.5636174E-02 | 1.5095808E-01 | -5.8396935E-01 | 8.163883E-01 | -3.5207862E-01 |
| 5 | 10.000009 | 4.7123716E-02 | 4.2991079E-02 | 4.8513067E-02 | -1.0667783E-01 | 4.6743601E-01 | -2.4504978E-01 |
| 6 | 4.1238214 | -1.2819542E-01 | -7.7877029E-02 | 2.5896284E-01 | -2.4813419E-01 | 6.4372891E-02 | 0 |
| 7 | -2.2808129 | -1.015961E-01 | -6.0452884E-02 | 1.1771751E-01 | -4.6497424E-02 | 2.436782E-02 | 0 |
| 8 | 0.0874605 | 1.0782875E-01 | 6.4061724E-02 | -1.8937429E-01 | 1.9663116E-01 | -9.8025674E-02 | 1.4531885E-02 |
| 9 | -2.5607581 | 2.9513392E-02 | 1.0249242E-01 | -1.0926751E-01 | 4.4858286E-02 | -9.987611E-03 | 5.4216417E-04 |
| 10 | -30.000009 | -8.3910947E-02 | 3.9014527E-02 | -1.1950953E-02 | 2.4345997E-03 | -2.7593752E-04 | 1.2370228E-05 |
| 11 | -10.0000089 | -9.0120872E-02 | 3.7461949E-02 | -1.2606655E-02 | 2.4300184E-03 | -2.41685E-04 | 9.3477167E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.254 | mm | 0.017 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
