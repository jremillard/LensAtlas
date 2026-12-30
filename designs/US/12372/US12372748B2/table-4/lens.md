# Miniature camera lens, 7 elements, 1.968 mm, f/2.2

- lens: US12372748B2/table-4
- source: US12372748B2
- example: Table 4, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.968
- f_number: 2.2
- half_field_deg: 58.5
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Vivo from a patent on wide-angle lenses for telephones. It has 7 elements
and 14 aspheric surfaces. The focal length is 1.968 mm at f/2.2, with a half field of 58.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.899 | 0.61 | 1.54 / 55.98 | element 1, asphere |
| 2 | 1.617 | 0.723 | air | asphere |
| 3 | 3.4 | 0.616 | 1.67 / 19.24 | element 2, asphere |
| 4 | 4.417 | 0.414 | air | asphere |
| 5 | 4.555 | 0.346 | 1.54 / 55.98 | element 3, asphere |
| 6 | 6.548 | 0.19 | air | asphere |
| 7 | infinity | -0.067 | air |  |
| 8 | 3.246 | 0.818 | 1.54 / 55.98 | element 4, asphere |
| 9 | -1.423 | 0.041 | air | asphere |
| 10 | 7.965 | 0.344 | 1.67 / 19.24 | element 5, asphere |
| 11 | 2.479 | 0.685 | air | asphere |
| 12 | -3.552 | 0.815 | 1.54 / 55.98 | element 6, asphere |
| 13 | -0.847 | 0.05 | air | asphere |
| 14 | 2.773 | 0.488 | 1.64 / 23.53 | element 7, asphere |
| 15 | 0.843 | 0.654 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 | filter |
| 17 | infinity | 0.2923411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.263 | 1.6717E-03 | 2.2316E-03 | -6.0726E-04 | 8.3211E-05 | -5.7889E-06 | 1.6764E-07 | 1.482E-10 |
| 2 | -1.506 | 2.4451E-02 | -4.2097E-03 | 2.2202E-02 | -1.1083E-02 | 3.6529E-03 | -6.0279E-04 | -5.6906E-07 |
| 3 | 1.798 | 4.0471E-02 | 1.7912E-02 | -1.2223E-02 | 1.6447E-02 | -1.0983E-02 | 1.8801E-03 | 6.6582E-05 |
| 4 | 7.257 | 1.3842E-01 | -3.5595E-02 | 1.415E-01 | -1.7196E-01 | 7.0048E-02 | 3.7162E-03 | -1.7473E-03 |
| 5 | -27.132 | -1.6975E-03 | -1.3339E-01 | -1.5762E-01 | 3.3418E-01 | -2.0899E-01 | -1.6708E-02 | 6.3973E-02 |
| 6 | -102.557 | -1.0898E-03 | -1.3797E-01 | -3.1083E-01 | 1.0694E+00 | -1.2872E+00 | 6.4562E-01 | 1.0557E-01 |
| 8 | 3.585 | 7.8356E-02 | -1.9178E-01 | 5.2708E-01 | -1.0584E+00 | 7.6979E-01 | 8.374E-02 | 7.2447E-02 |
| 9 | -20.417 | -4.6447E-01 | 8.9493E-01 | -1.2958E+00 | 1.0158E+00 | -4.0659E-01 | 5.5474E-02 | -4.3682E-02 |
| 10 | 21.713 | 1.2647E-02 | -7.407E-01 | 2.0012E+00 | -3.2776E+00 | 2.8035E+00 | -1.0576E+00 | -1.8175E-02 |
| 11 | -4.233 | -1.0752E-01 | 6.3542E-02 | -3.5757E-02 | 9.2411E-03 | -1.3824E-03 | 5.2651E-04 | -1.2139E-04 |
| 12 | -1.403 | 5.4769E-02 | -3.351E-02 | 7.5609E-03 | 5.6161E-04 | -1.1805E-04 | 6.5109E-05 | -1.3057E-05 |
| 13 | -4.241 | -9.6885E-02 | 8.4793E-02 | -4.2704E-02 | 1.5663E-02 | -3.2564E-03 | 2.6337E-04 | 7.8935E-07 |
| 14 | -0.252 | -1.3193E-01 | 3.3434E-02 | -5.7303E-03 | 7.0492E-04 | -6.6499E-05 | 4.2679E-06 | -1.316E-07 |
| 15 | -5.886 | -5.2675E-02 | 1.3235E-02 | -2.4737E-03 | 2.7234E-04 | -1.4633E-05 | 8.5501E-08 | 1.4699E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.05 | mm | 0.15 | printed | text before table 4 in text.md: 1.9 mm < focal length < 2.2 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no material for the filter; index 1.5168 is assumed. It prints no distance from
  the filter to the image either.
- **Lost sign:** K of surface 13 (rear of lens 6) is printed as 4.241; -4.241 is used. With the
  printed sign the surface would end inside its printed half diameter.
- **Lost sign:** A12 of surface 9 (rear of lens 4) is printed as 0.40659; -0.40659 is used. The
  other two lenses of the patent have this sign, and only with it the image is sharp over the field
  (blur below 0.03 mm, more than 0.08 mm as printed).
- **Lost sign:** A6 of surface 2 (rear of lens 1) is printed as 0.0042097; -0.0042097 is used. The
  other two lenses of the patent have this sign, and only with it the image is sharp over the field
  (blur below 0.03 mm, more than 0.08 mm as printed).
- The text prints only a range for the focal length: 1.9 to 2.2 mm. The value in the header is
  calculated from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
