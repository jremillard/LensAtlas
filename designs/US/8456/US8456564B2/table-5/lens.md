# Miniature camera lens, 6 elements

- lens: US8456564B2/table-5
- source: US8456564B2
- example: Table 5, in text.md
- type: miniature camera lens
- elements: 6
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

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and mobile terminal". It has 6 elements and 6 aspheric surfaces. The patent prints no focal length; the table gives 2.775 mm.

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
| 1 | 1.032 | 0.33 | 1.507 / 54 | element 1, asphere |
| 2 | infinity | 0.492 | 1.591 / 55.694 | stop |
| 3 | infinity | 0.085 | 1.574 / 29 | element 2 |
| 4 | 7.358 | 0.285 | air | asphere |
| 5 | -9.077 | 0.25 | 1.574 / 29 | element 3, asphere |
| 6 | infinity | 0.65 | 1.591 / 55.694 |  |
| 7 | infinity | 0.25 | 1.574 / 29 | element 4 |
| 8 | -119.059 | 0.448 | air | asphere |
| 9 | -1.884 | 0.05 | 1.574 / 29 | element 5, asphere |
| 10 | infinity | 0.3 | 1.591 / 55.694 |  |
| 11 | infinity | 0.1 | 1.574 / 29 | element 6 |
| 12 | 4.406 | 0.049 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.3005 | -4.475E-02 | -3.002E-01 | 1.436E+00 | -3.595E+00 | -6.826E+00 | 3.901E+01 | -2.766E+01 |
| 4 | 30.7 | -1.044E-01 | -4.187E-01 | 5.266E-01 | 1.994E+00 | -2.04E+01 | -2.553E+01 | 1.798E+02 |
| 5 | -1802 | -6.085E-01 | 1.068E+00 | -6.408E+00 | 1.854E+00 | 3.156E+01 | -6.853E+01 | -2.928E+01 |
| 8 | -1000 | 5.002E-02 | -4.435E-02 | 1.406E-02 | -1.776E-02 | 2.029E-04 | 1.411E-02 | 1.418E-04 |
| 9 | 0.3736 | 1.028E-01 | 3.6E-02 | -1.61E-02 | -8.223E-04 | 1.527E-03 | 8.519E-05 | 0 |
| 12 | -100000000000 | 1.606E-01 | -2.456E-01 | 1.465E-01 | -2.586E-02 | -5.853E-03 | 8.95E-04 | 4.44E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -3.558E+01 | -1.125E+01 |
| 4 | -3.019E+01 | -3.271E+02 |
| 5 | -7.829E+01 | -2.395E+02 |
| 8 | -8.195E-03 | 2.898E-03 |
| 9 | 0 | 0 |
| 12 | 5.743E-05 | -3.681E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.049 | mm | 0.056 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.775 mm follows from the table.
