# Small camera lens, 4 elements, 4.13 mm, f/2.79

- lens: US8537473B2/embodiment-2
- source: US8537473B2
- example: Example 2 (Tables 4 to 6), in text.md
- type: camera lens, phone
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.13
- f_number: 2.79
- half_field_deg: 32.37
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
- Half field: 32.37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.60438 | 0.512 | 1.553 / 71.7 | element 1, asphere |
| 2 | 16.6459 | 0.024 | air | asphere |
| 3 | infinity | 0.171 | air | stop |
| 4 | 6.33843 | 0.254 | 1.633 / 23.24 | element 2, asphere |
| 5 | 2.62832 | 0.801 | air | asphere |
| 6 | -1.9464 | 0.942 | 1.543 / 56.8 | element 3, asphere |
| 7 | -0.8827 | 0.286 | air | asphere |
| 8 | -7.121 | 0.446 | 1.531 / 55.7 | element 4, asphere |
| 9 | 1.53225 | 1.092 | air | asphere |
| 10 | infinity | 0.31 | 1.517 / 64.17 | filter |
| 11 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.798 | 9.0572E-03 | 1.77254E-02 | -1.35398E-01 | 1.83509E-01 | -1.52003E-01 |
| 2 | 150.947 | -2.9345E-02 | -2.69649E-01 | 9.85391E-01 | -2.0688E+00 | 1.5864E+00 |
| 4 | 23.477 | -3.56004E-02 | 3.71676E-02 | -2.44704E-02 | -2.3109E-01 | 3.92838E-01 |
| 5 | 2.968 | 1.95824E-02 | 1.25622E-01 | -2.93993E-01 | 4.44073E-01 | -1.84731E-01 |
| 6 | -0.802 | -9.25653E-02 | -5.32063E-02 | 2.03386E-01 | -2.603E-01 | 1.26063E-01 |
| 7 | -3.068 | -1.51832E-01 | 7.66839E-02 | -3.33611E-02 | 1.15582E-02 | -1.12596E-03 |
| 8 | -197.741 | -7.20664E-03 | 3.29028E-03 | 3.03511E-04 | -1.7762E-04 | 1.14688E-05 |
| 9 | -11.01 | -3.28719E-02 | 5.81073E-03 | -1.09562E-03 | 1.62373E-04 | -1.10765E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.13 | mm | 0.0165 | printed | lens table of Table 6 |
| bf | paraxial image distance from the last surface |  | 0.14 | mm | 0.017 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The columns A to E of the table of aspheres are the terms of the powers 4 to 12.
- Misprint corrected: K of surface 6 (S5) is -0.802, the table prints -8.02. With it the spots
  become three to eight times smaller, and the sister example has -0.411.
- The table was read by an AI from the text of the patent and traced before it was taken.
