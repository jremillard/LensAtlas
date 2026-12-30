# Miniature camera lens, 5 elements, 2.76 mm

- lens: US8000037B2/table-19
- source: US8000037B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and mobile terminal". It has 5 elements and 6 aspheric surfaces. The focal length is 2.76 mm.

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
- Field: image heights up to 0.7772.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.952295954 | 0.35 | 1.48749 / 70.45 | element 1, asphere |
| 2 | -4.105889586 | 0.348086 | 1.5737 / 29 | element 2 |
| 3 | 25.8190492 | 0.441 | air | asphere |
| 4 | -4.865878968 | 1.249 | 1.5737 / 29 | element 3, asphere |
| 5 | 321.3645969 | 0.223074 | air | asphere |
| 6 | -1.759377165 | 0.05 | 1.5737 / 29 | element 4, asphere |
| 7 | infinity | 0.3 | 1.48749 / 70.44 | filter or cover glass |
| 8 | infinity | 0.13 | 1.5737 / 29 | element 5 |
| 9 | 15.16181409 | 0.078878 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.2142 | -5.725E-02 | -3.994E-01 | 1.641E+00 | -3.582E+00 | -8.302E+00 | 3.339E+01 | -3.042E+01 | 9.615E+00 | 2.951E+00 |
| 3 | -3903 | -5.336E-02 | -5.659E-01 | 2.938E+00 | -1.08E+01 | -5.647E+00 | 5.491E+01 | 1.365E+01 | -3.019E+01 | -3.271E+02 |
| 4 | -100.8 | -5.8E-01 | 5.138E-01 | -6.586E+00 | 6.694E+00 | 1.86E+01 | -2.639E+01 | -1.395E+02 | -7.83E+01 | -2.395E+02 |
| 5 | -10000 | 1.142E-01 | -1.173E-01 | 4.579E-02 | 4.47E-03 | -6.843E-03 | -1.616E-03 | 1.154E-03 | 1.103E-04 | -6.423E-05 |
| 6 | -2.64 | 1.523E-01 | -1.986E-02 | -4.479E-03 | 3.572E-04 | 3.567E-04 | -3.223E-05 | 0 | 0 | 0 |
| 9 | -1E+07 | 2.27E-01 | -3.289E-01 | 1.522E-01 | -1.753E-02 | -4.935E-03 | 5.359E-04 | 2.729E-04 | 2.907E-05 | -1.991E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.011 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
