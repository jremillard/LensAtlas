# Miniature camera lens, 6 elements

- lens: US8000037B2/table-1
- source: US8000037B2
- example: Table 1, in text.md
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
and mobile terminal". It has 6 elements and 6 aspheric surfaces. The patent prints no focal length; the table gives 2.793 mm.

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
| 1 | 0.926 | 0.35 | 1.507 / 54 | element 1, asphere |
| 2 | infinity | 0.385 | 1.587 / 50.919 | stop |
| 3 | infinity | 0.092 | 1.574 / 29 | element 2 |
| 4 | 5 | 0.4 | air | asphere |
| 5 | -4.704 | 0.224 | 1.574 / 29 | element 3, asphere |
| 6 | infinity | 0.797 | 1.587 / 50.919 |  |
| 7 | infinity | 0.231 | 1.574 / 29 | element 4 |
| 8 | -215.669 | 0.16 | air | asphere |
| 9 | -1.863 | 0.05 | 1.574 / 29 | element 5, asphere |
| 10 | infinity | 0.3 | 1.587 / 50.919 |  |
| 11 | infinity | 0.13 | 1.574 / 29 | element 6 |
| 12 | 6.849 | 0.058 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2626 | -3.537E-02 | -4.638E-01 | 2.01E+00 | -3.185E+00 | -9.518E+00 | 3.442E+01 | -3.561E+01 |
| 4 | 6.205 | 9.448E-03 | -2.448E-01 | 2.828E+00 | -1.171E+01 | 1.334E+00 | 5.492E+01 | 1.366E+01 |
| 5 | -35.95 | -4.986E-01 | 4.747E-01 | -6.496E+00 | 8.956E+00 | 1.709E+01 | -5.982E+01 | -2.928E+01 |
| 8 | -1000 | 7.714E-02 | -1.096E-01 | 4.982E-02 | 1.557E-04 | -8.714E-03 | -1.259E-03 | 1.202E-03 |
| 9 | -2.494 | 1.43E-01 | -2.416E-02 | -4.832E-03 | 8.509E-04 | 6.818E-04 | -1.263E-04 | 0 |
| 12 | -1000 | 1.857E-01 | -3.212E-01 | 1.556E-01 | -1.705E-02 | -5.055E-03 | 4.659E-04 | 2.479E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 9.604E+00 | 2.944E+00 |
| 4 | -3.019E+01 | -3.271E+02 |
| 5 | -7.829E+01 | -2.395E+02 |
| 8 | 2.678E-04 | -8.898E-05 |
| 9 | 0 | 0 |
| 12 | 2.593E-05 | -1.654E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.058 | mm | 0.056 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.793 mm follows from the table.
