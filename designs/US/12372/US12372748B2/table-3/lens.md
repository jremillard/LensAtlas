# Miniature camera lens, 7 elements, 2.184 mm, f/2.2

- lens: US12372748B2/table-3
- source: US12372748B2
- example: Table 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.184
- f_number: 2.2
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Vivo from a patent on wide-angle lenses for telephones. It has 7 elements
and 14 aspheric surfaces. The focal length is 2.184 mm at f/2.2, with a half field of 56 degrees.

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
- Half field: 56 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.147 | 0.383 | 1.54 / 55.98 | element 1, asphere |
| 2 | 1.585 | 0.74 | air | asphere |
| 3 | 3.782 | 0.549 | 1.67 / 19.24 | element 2, asphere |
| 4 | 4.598 | 0.405 | air | asphere |
| 5 | 4.356 | 0.309 | 1.54 / 55.98 | element 3, asphere |
| 6 | 7.285 | 0.223 | air | asphere |
| 7 | infinity | -0.067 | air |  |
| 8 | 3.519 | 0.905 | 1.54 / 55.98 | element 4, asphere |
| 9 | -1.391 | 0.045 | air | asphere |
| 10 | 6.889 | 0.312 | 1.67 / 19.24 | element 5, asphere |
| 11 | 2.353 | 0.719 | air | asphere |
| 12 | -2.966 | 0.884 | 1.54 / 55.98 | element 6, asphere |
| 13 | -0.817 | 0.044 | air | asphere |
| 14 | 2.834 | 0.45 | 1.64 / 23.53 | element 7, asphere |
| 15 | 0.802 | 0.69 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 | filter |
| 17 | infinity | 0.3224503 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.197 | -3.1866E-03 | 2.4055E-03 | -5.0869E-04 | 7.7565E-05 | -7.44E-06 | 3.3069E-07 | 0 |
| 2 | -1.602 | 3.2111E-02 | -9.6591E-03 | 2.2761E-02 | -1.3793E-02 | 5.3743E-03 | -8.137E-04 | 0 |
| 3 | 4.922 | 5.9161E-02 | 9.9495E-03 | -9.6578E-03 | 1.1162E-02 | -4.6391E-03 | 1.4396E-04 | 0 |
| 4 | 20.075 | 1.6723E-01 | -5.4682E-02 | 1.0317E-01 | -1.0234E-02 | -8.8537E-02 | 5.0503E-02 | 0 |
| 5 | 0.319 | 0 | -1.4135E-01 | -7.1823E-02 | 7.2738E-02 | 4.8641E-02 | -2.1814E-02 | 0 |
| 6 | -66.625 | 0 | -1.703E-01 | -1.8737E-02 | 7.5699E-02 | 2.0194E-01 | -1.4507E-01 | 0 |
| 8 | -22.303 | 1.4491E-01 | -1.9148E-01 | 2.1718E-01 | -1.1065E-01 | -1.6275E-01 | 1.8832E-01 | 0 |
| 9 | -13.086 | -3.5093E-01 | 4.7545E-01 | -5.3545E-01 | 2.3137E-01 | 5.0934E-02 | -7.148E-02 | 0 |
| 10 | -156.166 | 0 | -3.4307E-01 | 5.3895E-01 | -6.3597E-01 | 4.1154E-01 | -1.6423E-01 | 0 |
| 11 | 0.136 | -1.5034E-01 | 7.6507E-02 | -5.0865E-02 | 2.1449E-02 | -4.4636E-03 | 2.7813E-04 | 0 |
| 12 | -0.108 | 3.3667E-02 | -3.628E-02 | 1.3371E-02 | 1.174E-03 | -9.8002E-04 | 1.864E-05 | 0 |
| 13 | -4.353 | -1.041E-01 | 7.0592E-02 | -3.9138E-02 | 1.628E-02 | -3.5053E-03 | 2.8577E-04 | 0 |
| 14 | -0.143 | -1.3033E-01 | 3.3647E-02 | -5.896E-03 | 6.9555E-04 | -6.4353E-05 | 4.6283E-06 | -1.7408E-07 |
| 15 | -5.808 | -4.8125E-02 | 1.2079E-02 | -2.2631E-03 | 2.5432E-04 | -1.48E-05 | 1.8861E-07 | 1.0882E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.05 | mm | 0.15 | printed | text before table 3 in text.md: 1.9 mm < focal length < 2.2 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no material for the filter; index 1.5168 is assumed. It prints no distance from
  the filter to the image either.
- **Lost sign:** A12 of surface 3 (front of lens 2) is printed as 0.0046391; -0.0046391 is used. The
  other two lenses of the patent have this sign, and only with it the image is sharp over the field
  (blur below 0.03 mm, more than 0.08 mm as printed).
- The text prints only a range for the focal length: 1.9 to 2.2 mm. The value in the header is
  calculated from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
