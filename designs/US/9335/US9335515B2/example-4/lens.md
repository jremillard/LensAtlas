# Miniature camera lens, 5 elements, 4.061 mm

- lens: US9335515B2/example-4
- source: US9335515B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.061
- f_number: 2.4
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.061 mm.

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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.22703 | 0.634 | 1.544 / 55.9 | element 1, asphere |
| 2 | 13.97925 | 0.029 | air | asphere |
| 3 | infinity | 0.031 | air | stop |
| 4 | -11.5119 | 0.25 | 1.632 / 23.4 | element 2, asphere |
| 5 | 4.3482 | 0.282 | air | asphere |
| 6 | -6.6671 | 0.37 | 1.632 / 23.4 | element 3, asphere |
| 7 | -9.09017 | 0.58 | air | asphere |
| 8 | -2.61754 | 0.424 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.23551 | 0.282 | air | asphere |
| 10 | 12.82199 | 0.441 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.2889 | 0.3 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.532 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.2423734 | 2.8123464E-01 | -1.8160907E-01 | 3.6627911E-01 | -6.0709238E-01 | 6.5200054E-01 | -2.9617834E-01 |
| 2 | -21.000009 | 3.0173843E-02 | 1.2066873E-03 | 1.5392942E-01 | 6.1379207E-01 | 7.4516451E-01 | -2.8929518E-01 |
| 4 | -21.000009 | 8.8527938E-02 | 1.4073481E-01 | -5.5819575E-01 | 1.1830479E+00 | -1.3980197E+00 | 8.3869197E-01 |
| 5 | 9.000009 | 3.9010611E-02 | 6.2704527E-01 | -2.8476235E+00 | 7.9344925E+00 | -1.1577294E+01 | 7.6250131E+00 |
| 6 | -21.000005 | -1.087011E-01 | -4.3063559E-01 | 9.1544946E-01 | 1.6057649E+00 | 1.7412428E+00 | -1.0833441E+00 |
| 7 | 9.000009 | -3.0962616E-02 | -3.4926949E-01 | 8.4461541E-01 | -1.2022191E+00 | 9.5400949E-01 | -2.8579136E-01 |
| 8 | 3.0624369 | 3.9554427E-02 | 2.4972981E-01 | -8.0484376E-01 | 8.6467416E-01 | -4.6306956E-01 | 1.0630878E-01 |
| 9 | -8.6578967 | -2.0224009E-01 | 4.952505E-01 | -6.6894814E-01 | 4.3039164E-01 | -1.343878E-01 | 1.6543696E-02 |
| 10 | -16.232657 | -1.004043E-01 | 1.9567038E-02 | 7.431681E-03 | -3.8164869E-03 | 6.1751569E-04 | -3.5524734E-05 |
| 11 | -8.5639652 | -7.4387761E-02 | 2.0415344E-02 | -4.8507614E-03 | 7.4329729E-04 | -6.8437028E-05 | 3.0172355E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.061 | mm | 0.0162 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.997 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
