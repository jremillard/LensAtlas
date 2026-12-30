# Miniature camera lens, 6 elements, 2.55 mm, f/1.76

- lens: US10451843B2/table-5
- source: US10451843B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.55
- f_number: 1.76
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic device including the same". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.55 mm at f/1.76, with a half field of 39.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 1.76 (focal length divided by entrance pupil diameter).
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.252 | 0.258 | 1.5441 / 56.09 | element 1, asphere |
| 2 | 7.009 | 0.25 | air | asphere |
| 3 | infinity | -0.079 | air | stop |
| 4 | 1.457 | 0.585 | 1.5441 / 56.09 | element 2, asphere |
| 5 | -3.782 | 0.025 | air | asphere |
| 6 | 2.26 | 0.207 | 1.65038 / 21.52 | element 3, asphere |
| 7 | 1.268 | 0.329 | air | asphere |
| 8 | -500 | 0.418 | 1.5441 / 56.09 | element 4, asphere |
| 9 | -1.953 | 0.213 | air | asphere |
| 10 | -0.547 | 0.271 | 1.65038 / 21.52 | element 5, asphere |
| 11 | -0.649 | 0.025 | air | asphere |
| 12 | 1.381 | 0.529 | 1.5348 / 55.71 | element 6, asphere |
| 13 | 0.983 | 0.223 | air | asphere |
| 14 | infinity | 0.142 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.703 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.3109375E-02 | 5.824286E-02 | 6.2987192E-02 | -2.04234637E-01 | 2.62854686E-01 | -1.72614924E-01 | 5.4270428E-02 | -6.459795E-03 |
| 2 | 0 | -1.77472658E-01 | 2.11048904E-01 | 2.5596129E-02 | -1.78830828E-01 | -1.02049007E-01 | 5.07653337E-01 | -3.07690586E-01 | 0 |
| 4 | -0.890088269 | -1.30144075E-01 | 1.46600382E-01 | -1.27237687E-01 | -2.106855696E+00 | 8.647610755E+00 | -1.378132494E+01 | 7.877381376E+00 | 0 |
| 5 | -227.6024653 | -3.98984316E-01 | 1.453199196E+00 | -6.051887755E+00 | 1.62680503E+01 | -2.753115934E+01 | 2.859088365E+01 | -1.747394254E+01 | 5.164732533E+00 |
| 6 | -0.458974641 | -1.43410862E-01 | -3.52163083E-01 | 2.250341826E+00 | -6.742274128E+00 | 1.28111951E+01 | -1.331632796E+01 | 5.649760182E+00 | 0 |
| 7 | -8.439082258 | 1.91169221E-01 | -4.12868056E-01 | 7.40963997E-01 | -4.9441815E-01 | 4.4235924E-02 | 1.68040104E-01 | 0 | 0 |
| 8 | 0 | -2.02025722E-01 | 2.99115085E-01 | -1.70301562E+00 | 5.661161437E+00 | -1.148325642E+01 | 1.204686267E+01 | -4.443239625E+00 | 0 |
| 9 | 1.042593219 | -3.21010151E-01 | 1.4808152E-02 | 2.409532092E+00 | -6.811754679E+00 | 8.146891651E+00 | -4.231131747E+00 | 7.52398149E-01 | 0 |
| 10 | -1.875630227 | -3.57749865E-01 | 1.462311519E+00 | -1.08512138E-01 | -8.04721074E+00 | 1.705178564E+01 | -1.413131038E+01 | 4.252532202E+00 | 0 |
| 11 | -0.69940541 | 2.93021938E-01 | 1.321703045E+00 | -3.200900142E+00 | 3.659886245E+00 | -2.055494372E+00 | 5.75432746E-01 | -5.2326846E-02 | 0 |
| 12 | -20.32553299 | 1.95778013E-01 | -6.79941295E-01 | 6.91277598E-01 | -4.40888998E-01 | 1.87785282E-01 | -4.5018201E-02 | 4.361408E-03 | 0 |
| 13 | -8.455243416 | 4.6944544E-02 | -1.79383957E-01 | 1.35035532E-01 | -5.7518695E-02 | 1.3952568E-02 | -1.752998E-03 | 8.59E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.55 | mm | 0.021 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
