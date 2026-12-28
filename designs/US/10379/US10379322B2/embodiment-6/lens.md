# Miniature camera lens, 5 elements, 9.61 mm, f/2.73

- lens: US10379322B2/embodiment-6
- source: US10379322B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.61
- f_number: 2.73
- half_field_deg: 17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9.61 mm at f/2.73, with a half field of 17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.671 / 19.3 |  |
| 2 | infinity | 0.2 | air |  |
| 3 | 2.835 | 0.953 | 1.545 / 56.1 | element 1, asphere |
| 4 | 18.225 | 0.083 | air | asphere |
| 5 | infinity | 0.239 | air | stop |
| 6 | -6.037 | 0.355 | 1.65 / 21.5 | element 2, asphere |
| 7 | 3.109 | 0.505 | air | asphere |
| 8 | 3.214 | 0.984 | 1.671 / 19.3 | element 3, asphere |
| 9 | -7.291 | 0.04 | air | asphere |
| 10 | -21.158 | 0.505 | 1.582 / 30.2 | element 4, asphere |
| 11 | -2.785 | 0.04 | air | asphere |
| 12 | 12.111 | 0.511 | 1.671 / 19.3 | element 5, asphere |
| 13 | 1.841 | 2 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 4.033 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.37298 | 2.1683E-03 | 3.0248E-03 | -3.1849E-03 | 1.1332E-03 | -1.8332E-04 | 0 | 0 |
| 4 | -99 | 8.1205E-03 | -1.6465E-03 | 1.6937E-03 | -1.5408E-03 | 2.4116E-04 | 0 | 0 |
| 6 | -82.815 | -1.1828E-01 | 1.4031E-01 | -8.1881E-02 | 2.6581E-02 | -4.6943E-03 | 3.5782E-04 | 0 |
| 7 | -6.3967 | -1.2215E-01 | 1.297E-01 | -5.4056E-02 | 5.8609E-03 | 3.0161E-03 | -1.0634E-03 | 1.0136E-04 |
| 8 | -1.7789 | -4.5513E-02 | -2.1774E-03 | 2.4695E-02 | -1.5586E-02 | 4.2872E-03 | -5.3202E-04 | 2.3687E-05 |
| 9 | -95.942 | 3.0294E-02 | -1.1847E-01 | 1.2561E-01 | -6.8565E-02 | 2.0594E-02 | -3.2854E-03 | 2.2303E-04 |
| 10 | 90 | 7.1857E-02 | -1.5348E-01 | 1.4042E-01 | -6.7516E-02 | 1.7193E-02 | -2.3354E-03 | 1.4514E-04 |
| 11 | -26.248 | 5.7047E-03 | -7.7173E-02 | 1.0286E-01 | -6.3174E-02 | 1.9844E-02 | -3.2041E-03 | 2.1516E-04 |
| 12 | 29.596 | 4.6925E-02 | -1.7453E-01 | 2.2448E-01 | -1.5581E-01 | 5.9219E-02 | -1.1678E-02 | 9.3862E-04 |
| 13 | -10.29 | 8.4795E-02 | -1.4112E-01 | 1.5105E-01 | -1.0393E-01 | 4.2398E-02 | -9.2654E-03 | 8.3402E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.61 | mm | 0.0384 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.03 | mm | 0.0482 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.11 | mm | 0.0249 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.45 | mm | 0.0436 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
