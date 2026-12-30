# Miniature camera lens, 6 elements

- lens: US8000037B2/table-25
- source: US8000037B2
- example: Table 25, in text.md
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
and mobile terminal". It has 6 elements and 6 aspheric surfaces. The patent prints no focal length; the table gives 2.767 mm.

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
| 1 | 0.950136325 | 0.35 | 1.5251 / 56.341 | element 1, asphere |
| 2 | infinity | 0.388782488 | 1.601102 / 52.4711 | stop |
| 3 | infinity | 0.08 | 1.5834 / 30.228 | element 2 |
| 4 | 5 | 0.428910966 | air | asphere |
| 5 | -4.520770562 | 0.196960441 | 1.5834 / 30.228 | element 3, asphere |
| 6 | infinity | 0.816127106 | 1.601102 / 52.4711 |  |
| 7 | infinity | 0.204194509 | 1.5834 / 30.228 | element 4 |
| 8 | -58.30360867 | 0.175085968 | air | asphere |
| 9 | -1.773265987 | 0.05 | 1.5834 / 30.228 | element 5, asphere |
| 10 | infinity | 0.3 | 1.601102 / 52.4711 |  |
| 11 | infinity | 0.13 | 1.5834 / 30.228 | element 6 |
| 12 | 7.175290689 | 0.058060125 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2727 | -3.214E-02 | -4.508E-01 | 1.958E+00 | -3.208E+00 | -9.317E+00 | 3.472E+01 | -3.43E+01 |
| 4 | 5.162 | 8.159E-03 | -3.715E-01 | 3.332E+00 | -1.255E+01 | -5.437E-01 | 5.492E+01 | 1.366E+01 |
| 5 | -59.12 | -5.306E-01 | 3.984E-01 | -6.034E+00 | 8.841E+00 | 1.441E+01 | -5.982E+01 | -2.928E+01 |
| 8 | -1000000000 | 9.274E-02 | -1.122E-01 | 4.582E-02 | 1.185E-04 | -8.306E-03 | -1.119E-03 | 1.209E-03 |
| 9 | -8.778 | 1.192E-01 | -2.713E-02 | -3.607E-03 | 1.162E-03 | 6.475E-04 | -1.449E-04 | 0 |
| 12 | -1000000000 | 1.888E-01 | -3.226E-01 | 1.552E-01 | -1.717E-02 | -5.06E-03 | 4.677E-04 | 2.489E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 9.604E+00 | 2.944E+00 |
| 4 | -3.019E+01 | -3.271E+02 |
| 5 | -7.829E+01 | -2.395E+02 |
| 8 | 2.501E-04 | -9.719E-05 |
| 9 | 0 | 0 |
| 12 | 2.7E-05 | -1.611E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.0580601 | mm | 0.055 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.767 mm follows from the table.
