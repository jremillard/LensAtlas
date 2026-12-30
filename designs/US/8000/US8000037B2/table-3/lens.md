# Miniature camera lens, 6 elements

- lens: US8000037B2/table-3
- source: US8000037B2
- example: Table 3, in text.md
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
and mobile terminal". It has 6 elements and 6 aspheric surfaces. The patent prints no focal length; the table gives 2.771 mm.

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
| 1 | 0.929 | 0.32 | 1.507 / 54 | element 1, asphere |
| 2 | infinity | 0.367 | 1.565 / 61.701 | stop |
| 3 | infinity | 0.129 | 1.574 / 29 | element 2 |
| 4 | 5 | 0.4 | air | asphere |
| 5 | -5.074 | 0.094 | 1.574 / 29 | element 3, asphere |
| 6 | infinity | 0.952 | 1.487 / 70.44 |  |
| 7 | infinity | 0.177 | 1.574 / 29 | element 4 |
| 8 | -162.583 | 0.17 | air | asphere |
| 9 | -1.727 | 0.05 | 1.574 / 29 | element 5, asphere |
| 10 | infinity | 0.3 | 1.82 / 29.004 |  |
| 11 | infinity | 0.17 | 1.574 / 29 | element 6 |
| 12 | 5.722 | 0.049 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2688 | -3.546E-02 | -4.43E-01 | 1.98E+00 | -3.605E+00 | -9.849E+00 | 4.106E+01 | -3.183E+01 |
| 4 | 5.34 | 6.522E-03 | -1.058E-01 | 1.046E+00 | -2.184E+00 | -1.723E+01 | 5.747E+01 | 1.366E+01 |
| 5 | -14.22 | -4.543E-01 | 4.281E-01 | -5.903E+00 | 6.893E+00 | 1.78E+01 | -5.061E+01 | -3.04E+01 |
| 8 | -1000 | 7.941E-02 | -9.73E-02 | 3.848E-02 | 2.471E-03 | -8.244E-03 | -1.068E-03 | 1.246E-03 |
| 9 | -3.343 | 1.334E-01 | -2.671E-02 | -4.747E-03 | 1.237E-03 | 8.67E-04 | -1.959E-04 | 0 |
| 12 | -1000 | 1.775E-01 | -3.192E-01 | 1.618E-01 | -1.871E-02 | -6.078E-03 | 6.973E-04 | 2.866E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -7.537E+00 | -5.419E+01 |
| 4 | -3.019E+01 | -3.271E+02 |
| 5 | -8.285E+01 | -2.395E+02 |
| 8 | 2.664E-04 | -1.22E-04 |
| 9 | 0 | 0 |
| 12 | 2.898E-05 | -1.947E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.049 | mm | 0.055 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.771 mm follows from the table.
