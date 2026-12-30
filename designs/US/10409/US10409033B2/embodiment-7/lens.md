# Miniature camera lens, 5 elements, 8.299 mm, f/2.8

- lens: US10409033B2/embodiment-7
- source: US10409033B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.299
- f_number: 2.8
- half_field_deg: 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 8.299 mm at f/2.8, with a half field of
17.7 degrees.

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
- Half field: 17.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.55658 | 1.416629 | 1.48518 / 56.1003 | element 1, asphere |
| 3 | -8.30303 | 0.032574 | air | asphere |
| 4 | -45.2809 | 0.25 | 1.66059 / 20.40123 | element 2, asphere |
| 5 | 8.825224 | 0.483442 | air | asphere |
| 6 | 325.2802 | 0.246758 | 2.0018 / 19.32111 | element 3, asphere |
| 7 | 3.422842 | 1.07513 | air | asphere |
| 8 | -7.65635 | 0.789702 | 1.66059 / 20.40123 | element 4, asphere |
| 9 | -1.35298 | 0.024355 | air | asphere |
| 10 | -1.13915 | 0.244 | 1.87701 / 40.00308 | element 5, asphere |
| 11 | -4.32779 | 0.67 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.16734 |  |
| 13 | infinity | 0.897809 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.18691 | -4.967892E-03 | 3.691487E-03 | -2.762565E-03 | -3.08727E-04 | 3.43666E-04 | 1.98659E-04 | -1.23543E-04 |
| 3 | 0 | 3.0434606E-02 | -6.905411E-03 | -1.492041E-03 | 2.626201E-03 | -1.512125E-03 | -1.707722E-03 | 1.145666E-03 |
| 4 | 0 | -2.1368719E-02 | 1.2539298E-02 | -1.093004E-03 | -5.373573E-03 | 1.22147E-04 | 1.409709E-03 | 3.47271E-05 |
| 5 | -215.26 | -2.9533849E-02 | 3.159611E-03 | -5.360819E-03 | 9.560143E-03 | -3.765283E-03 | -1.092351E-03 | 1.044718E-03 |
| 6 | -2204441 | 2.5395561E-02 | 3.8383065E-02 | -9.1685618E-02 | -1.8342664E-02 | 6.9478028E-01 | -1.2843946E+00 | 7.0074574E-01 |
| 7 | 11.63239 | 5.3924862E-02 | 1.7926824E-01 | -5.5237348E-01 | 9.7136337E-01 | 6.9237483E-01 | -2.8802972E+00 | 1.6662102E+00 |
| 8 | 39.50452 | -5.0516792E-02 | -8.2589317E-02 | 6.9785576E-02 | -1.0739466E-02 | 6.071789E-03 | 9.375601E-03 | -3.532232E-03 |
| 9 | -0.54339 | -7.4617694E-02 | 4.2373677E-02 | 1.7540681E-02 | -8.075551E-03 | -2.2775955E-02 | -5.255464E-03 | 1.0551663E-02 |
| 10 | -2.88299 | -1.0499084E-01 | 1.1567057E-01 | -1.1457393E-02 | -4.2291227E-02 | 2.272883E-03 | 5.59E-03 | 2.45446E-04 |
| 11 | 0 | 4.8491682E-02 | -1.1887514E-02 | -1.0005116E-02 | 4.665908E-03 | -3.21E-04 | -3.4E-04 | 8.27339E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.299 | mm | 0.0332 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number and the field were added in the second check from the text of the patent.
