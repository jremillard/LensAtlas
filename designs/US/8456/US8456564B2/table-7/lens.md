# Camera lens, 7 elements

- lens: US8456564B2/table-7
- source: US8456564B2
- example: Table 7, in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device, and mobile
terminal". It has 7 elements and 7 aspheric surfaces. The patent prints no focal length; the table gives 2.765 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.923 | 0.33 | 1.507 / 54 | element 1, asphere |
| 2 | infinity | 0.3 | 1.53 / 48.91 | stop |
| 3 | infinity | 0.08 | 1.574 / 29 | element 2 |
| 4 | 5 | 0.336 | air | asphere |
| 5 | -3.144 | 0.075 | 1.574 / 29 | element 3, asphere |
| 6 | infinity | 0.359 | 1.53 / 48.91 |  |
| 7 | infinity | 0.1 | 1.574 / 29 | element 4 |
| 8 | -4.805 | 0.05 | air | asphere |
| 9 | infinity | 0.678 | 1.53 / 48.91 |  |
| 10 | infinity | 0.132 | 1.574 / 29 | element 5 |
| 11 | -277.22 | 0.2 | air | asphere |
| 12 | -1.681 | 0.05 | 1.574 / 29 | element 6, asphere |
| 13 | infinity | 0.3 | 1.53 / 48.91 |  |
| 14 | infinity | 0.1 | 1.574 / 29 | element 7 |
| 15 | 15.376 | 0.108 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2768 | -3.937E-02 | -2.964E-01 | 1.478E+00 | -3.81E+00 | -4.172E+00 | 2.598E+01 | -2.503E+01 |
| 4 | 20.43 | 2.874E-02 | -4.788E-01 | 3.302E+00 | -1.41E+01 | 3.198E+00 | 5.492E+01 | 1.366E+01 |
| 5 | -93.87 | -5.688E-01 | 9.324E-01 | -5.773E+00 | 5.954E+00 | 1.131E+01 | -5.986E+01 | -2.947E+01 |
| 8 | 20.8 | 1.618E-01 | 5.781E-02 | -6.961E-02 | -3.632E-02 | 2.855E-02 | 1.611E-02 | -7.643E-03 |
| 11 | -1000 | 1.294E-01 | -1.376E-01 | 4.805E-02 | 7.376E-03 | -8.223E-03 | -1.401E-03 | 1.201E-03 |
| 12 | -10.25 | 8.523E-02 | -1.79E-02 | 7.431E-04 | -3.752E-05 | 3.178E-04 | -5.945E-05 | 0 |
| 15 | -1000 | 2.224E-01 | -3.203E-01 | 1.521E-01 | -1.798E-02 | -5.086E-03 | 4.892E-04 | 2.648E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 9.604E+00 | 2.944E+00 |
| 4 | -3.019E+01 | -3.271E+02 |
| 5 | -7.938E+01 | -2.395E+02 |
| 8 | -1.873E-02 | 5.595E-02 |
| 11 | 2.209E-04 | -1.167E-04 |
| 12 | 0 | 0 |
| 15 | 3.593E-05 | -1.856E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.108 | mm | 0.055 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.765 mm follows from the table.
