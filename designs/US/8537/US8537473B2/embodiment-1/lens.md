# Small camera lens, 4 elements, 4.13 mm, f/3

- lens: US8537473B2/embodiment-1
- source: US8537473B2
- example: Example 1 (Tables 1 to 3), in text.md
- type: camera lens, phone
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.13
- f_number: 3
- half_field_deg: 17.2
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Premier Image Technology. The first element is glass with little dispersion,
the others are plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.43391 | 0.512 | 1.497 / 81.56 | element 1, asphere |
| 2 | 43.5293 | 0.024 | air | asphere |
| 3 | infinity | 0.171 | air | stop |
| 4 | 11.2157 | 0.254 | 1.607 / 26.64 | element 2, asphere |
| 5 | 3.01124 | 0.801 | air | asphere |
| 6 | -1.967 | 0.942 | 1.543 / 56.8 | element 3, asphere |
| 7 | -0.875 | 0.286 | air | asphere |
| 8 | -5.955 | 0.446 | 1.531 / 55.7 | element 4, asphere |
| 9 | 1.37092 | 1 | air | asphere |
| 10 | infinity | 0.31 | 1.517 / 64.17 | filter |
| 11 | infinity | 0.094 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.872 | 1.5257E-02 | 4.4502E-02 | -2.28525E-01 | 3.22734E-01 | -2.89938E-01 |
| 2 | 1.002 | -3.41824E-02 | -1.6418E-01 | 5.33581E-01 | -1.3403E+00 | 1.10061E+00 |
| 4 | -744.858 | 6.83487E-02 | -5.6552E-02 | -9.0245E-02 | 2.73556E-01 | -1.98698E-01 |
| 5 | 6.304 | 5.96129E-02 | 9.82812E-02 | -2.39474E-01 | 4.49993E-01 | -2.56024E-01 |
| 6 | -0.411 | -7.88085E-02 | -5.9641E-02 | 2.14626E-01 | -2.6615E-01 | 1.2378E-01 |
| 7 | -3.131 | -1.53571E-01 | 9.74889E-02 | -4.89157E-02 | 1.82063E-02 | -3.06305E-03 |
| 8 | -4.127 | 1.86564E-02 | 9.33651E-04 | -1.54492E-03 | 3.76513E-04 | -3.96035E-05 |
| 9 | -10.526 | -3.54344E-02 | 1.13641E-02 | -2.88105E-03 | 4.29036E-04 | -2.63077E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.13 | mm | 0.0165 | printed | lens table of Table 3 |
| bf | paraxial image distance from the last surface |  | 0.094 | mm | 0.02 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the aspheres names the columns A2 to A10. They are the terms of the powers 4 to 12:
  only then the printed focal length follows. The table of the second example calls the same columns
  A to E.
- The full field is printed as 34.4 degrees; the second example with nearly the same lens has 64.74
  degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
