# Miniature camera lens, 5 elements

- lens: US8000037B2/table-9
- source: US8000037B2
- example: Table 9, in text.md
- type: miniature camera lens
- elements: 5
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
and mobile terminal". It has 5 elements and 6 aspheric surfaces. The patent prints no focal length; the table gives 2.772 mm.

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
| 1 | 0.919 | 0.35 | 1.507 / 54 | element 1, asphere |
| 2 | infinity | 0.394 | 1.59 / 59.698 | stop |
| 3 | infinity | 0.08 | 1.574 / 29 | element 2 |
| 4 | 5 | 0.403 | air | asphere |
| 5 | -4.409 | 1.249 | 1.574 / 29 | element 3, asphere |
| 6 | -175.543 | 0.163 | air | asphere |
| 7 | -1.837 | 0.05 | 1.574 / 29 | element 4, asphere |
| 8 | infinity | 0.301 | 1.59 / 59.698 |  |
| 9 | infinity | 0.13 | 1.574 / 29 | element 5 |
| 10 | 6.557 | 0.058 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2607 | -3.857E-02 | -4.444E-01 | 2.025E+00 | -3.398E+00 | -1.039E+01 | 3.37E+01 | -2.501E+01 |
| 4 | 6.72 | 8.359E-03 | -2.423E-01 | 3.094E+00 | -1.29E+01 | 3.209E+00 | 5.492E+01 | 1.366E+01 |
| 5 | -40.78 | -5.199E-01 | 4.186E-01 | -6.256E+00 | 9.14E+00 | 1.409E+01 | -5.982E+01 | -2.928E+01 |
| 6 | -100000 | 8.582E-02 | -1.1E-01 | 5.117E-02 | 7.913E-04 | -8.594E-03 | -1.245E-03 | 1.174E-03 |
| 7 | -2.901 | 1.455E-01 | -2.46E-02 | -4.527E-03 | 7.748E-04 | 6.755E-04 | -1.322E-04 | 0 |
| 10 | -1000 | 1.779E-01 | -3.197E-01 | 1.559E-01 | -1.71E-02 | -5.072E-03 | 4.573E-04 | 2.457E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 9.604E+00 | 2.944E+00 |
| 4 | -3.019E+01 | -3.271E+02 |
| 5 | -7.829E+01 | -2.395E+02 |
| 6 | 2.408E-04 | -9.665E-05 |
| 7 | 0 | 0 |
| 10 | 2.663E-05 | -1.611E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.058 | mm | 0.055 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.772 mm follows from the table.
