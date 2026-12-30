# Miniature camera lens, 5 elements, 4.178 mm, f/1.71

- lens: US8908289B2/example-2
- source: US8908289B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.178
- f_number: 1.71
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 4.178 mm at
f/1.71, with a half field of 28.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.3993 | 0.5 | 1.9 / 23.9 | element 1, asphere |
| 2 | -25.6679 | 0.2 | air | asphere |
| 3 | 1.7662 | 1.119 | 1.4714 / 76.6 | element 2, asphere |
| 4 | 207.9396 | 0.207 | air | asphere |
| 5 | infinity | 0.485 | air | stop |
| 6 | -1.9685 | 0.656 | 1.6318 / 23.2 | element 3, asphere |
| 7 | -3.2046 | 0.406 | air | asphere |
| 8 | 1.4978 | 0.487 | 1.5311 / 55.4 | element 4, asphere |
| 9 | 1.603 | 0.55 | air | asphere |
| 10 | 2.2477 | 0.495 | 1.5311 / 55.4 | element 5, asphere |
| 11 | 1.7991 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.000119 | 0 | 3.349588E-03 | 0 | -9.016069E-04 | 0 | 1.115847E-04 | 0 |
| 2 | -0.0275008 | 0 | 2.985867E-03 | 0 | -5.583539E-04 | 0 | 6.971573E-05 | 0 |
| 3 | -0.1949546 | -9.245654E-03 | 1.180609E-02 | -1.22677E-02 | 2.85153E-04 | 2.80411E-03 | -1.168005E-02 | 6.517308E-04 |
| 4 | -23.4722 | -1.368469E-02 | 6.279852E-03 | -1.940008E-02 | -6.420045E-03 | 1.023626E-03 | 1.993796E-03 | 4.511899E-04 |
| 6 | -0.92390476 | 0 | -5.062274E-02 | 0 | 4.290068E-02 | 0 | -1.500587E-02 | 0 |
| 7 | -1.05727654 | 0 | -1.101066E-01 | 0 | 1.501998E-01 | 0 | -1.091395E-01 | 0 |
| 8 | -0.6895159 | 0 | -1.56556E-01 | 0 | 5.215841E-02 | 0 | -1.726363E-02 | 0 |
| 9 | -0.98217139 | 0 | -8.825229E-02 | 0 | 1.038832E-02 | 0 | 9.994994E-04 | 0 |
| 10 | -13.62051 | 0 | -3.540275E-02 | 0 | 8.579314E-03 | 0 | 6.100984E-04 | 0 |
| 11 | -9.142626 | 0 | -2.405794E-02 | 0 | -1.449985E-03 | 0 | 1.92386E-03 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -3.611838E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -4.500446E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.567788E-02 | -8.300735E-04 | -1.09931E-02 | -6.611211E-05 | 3.664273E-03 | 1.978951E-04 | -7.230438E-04 |
| 4 | -1.201437E-03 | 8.6386E-04 | -1.28755E-04 | -1.312558E-03 | -1.275343E-03 | 1.368547E-03 | 0 |
| 6 | 1.195254E-02 | 0 | 3.328796E-03 | 0 | 2.711207E-03 | 0 | -6.854147E-03 |
| 7 | 7.010048E-02 | 0 | -2.471107E-02 | 0 | 7.055736E-03 | 0 | -1.622285E-03 |
| 8 | 3.002528E-03 | 0 | -8.845754E-06 | 0 | -9.223378E-05 | 0 | 8.80932E-06 |
| 9 | -3.904618E-04 | 0 | -4.425986E-04 | 0 | 1.715282E-04 | 0 | -2.032296E-05 |
| 10 | -3.463127E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -2.248906E-04 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.178 | mm | 0.0167 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
