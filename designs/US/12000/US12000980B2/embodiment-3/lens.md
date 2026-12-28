# Miniature camera lens, 6 elements, 2.9 mm, f/2.25

- lens: US12000980B2/embodiment-3
- source: US12000980B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.25
- half_field_deg: 43.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.9 mm at f/2.25, with a half field
of 43.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.875 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.065 | 0.332 | 1.544 / 56.08 | 1 in the patent, element 1, asphere |
| 3 | 3.204 | 0.04 | air | 2 in the patent, asphere |
| 4 | 7.365 | 0.191 | 1.6913 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 3.588 | 0.207 | air | 4 in the patent, asphere |
| 6 | 138.499 | 0.228 | 1.6173 / 26.22 | 5 in the patent, element 3, asphere |
| 7 | -20.235 | 0.206 | air | 6 in the patent, asphere |
| 8 | 4.001 | 0.224 | 1.6497 / 21.45 | 7 in the patent, element 4, asphere |
| 9 | 3.9 | 0.444 | air | 8 in the patent, asphere |
| 10 | 2.876 | 0.402 | 1.544 / 56.06 | 9 in the patent, element 5, asphere |
| 11 | -4.428 | 0.358 | air | 10 in the patent, asphere |
| 12 | -1.838 | 0.268 | 1.5352 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 1.574 | 0.1 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.24 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6126 | 1.4106E-01 | 3.4685E-01 | -4.1913E+00 | 2.7909E+01 | -1.1721E+02 | 2.9695E+02 | -4.5245E+02 |
| 3 | 4.5589 | -2.415E-01 | -1.0374E-01 | -9.7797E-01 | 1.9499E+01 | -1.1991E+02 | 3.8019E+02 | -6.3735E+02 |
| 4 | 53.278 | -1.4658E-01 | 4.1353E-01 | -2.2177E+00 | 2.8777E+01 | -1.6651E+02 | 5.3887E+02 | -9.6499E+02 |
| 5 | -51.736 | 2.3233E-01 | 4.4565E-01 | -4.9841E+00 | 7.1385E+01 | -5.3129E+02 | 2.3435E+03 | -6.108E+03 |
| 6 | 1500 | -2.1959E-01 | 5.8217E-01 | -4.423E+00 | 2.0194E+01 | -7.4284E+01 | 2.3338E+02 | -5.657E+02 |
| 7 | 622.78 | -3.2913E-01 | 6.0169E-01 | -5.1232E-01 | -2.2046E+01 | 1.6861E+02 | -6.3839E+02 | 1.3696E+03 |
| 8 | -306.45 | 6.0534E-02 | -2.9113E+00 | 1.9468E+01 | -8.8033E+01 | 2.6405E+02 | -5.2384E+02 | 6.5515E+02 |
| 9 | -45.019 | -3.0852E-01 | 4.9965E-01 | -9.3205E-01 | 1.4071E+00 | -1.741E+00 | 1.4682E+00 | -7.273E-01 |
| 10 | -18.312 | -2.8344E-02 | -1.0994E-01 | -4.4857E-02 | 4.5187E-01 | -8.6211E-01 | 7.3052E-01 | -3.0975E-01 |
| 11 | 4.8536 | 1.044E-02 | -2.734E-01 | 5.0619E-01 | -2.2573E-01 | -2.9679E-01 | 3.9669E-01 | -1.8878E-01 |
| 12 | -1.7537 | -8.7026E-01 | 1.6542E+00 | -1.5237E+00 | 8.5697E-01 | -3.1205E-01 | 7.4163E-02 | -1.1144E-02 |
| 13 | -28.809 | -4.2517E-01 | 6.5152E-01 | -5.3092E-01 | 2.6535E-01 | -8.5698E-02 | 1.794E-02 | -2.3546E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.6997E+02 | -1.2132E+02 |
| 3 | 5.1539E+02 | -1.5725E+02 |
| 4 | 9.038E+02 | -3.654E+02 |
| 5 | 8.756E+03 | -5.3116E+03 |
| 6 | 8.4254E+02 | -4.9738E+02 |
| 7 | -1.5884E+03 | 7.8345E+02 |
| 8 | -4.6771E+02 | 1.4471E+02 |
| 9 | 1.8747E-01 | -1.9318E-02 |
| 10 | 6.4807E-02 | -5.3505E-03 |
| 11 | 4.159E-02 | -3.5588E-03 |
| 12 | 9.6357E-04 | -3.6617E-05 |
| 13 | 1.7642E-04 | -5.7654E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.875 deg | 2.92 | mm | 0.0584 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
