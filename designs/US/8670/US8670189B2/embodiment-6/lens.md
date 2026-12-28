# Miniature camera lens, 4 elements, 2.9 mm, f/2.58

- lens: US8670189B2/embodiment-6
- source: US8670189B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.58
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.9 mm at f/2.58, with a
half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.016 | air | stop |
| 2 | 1.60264 | 0.506 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.4247 | 0.437 | air | asphere |
| 4 | -1.1606 | 0.352 | 1.65 / 21.4 | element 2, asphere |
| 5 | -3.7 | 0.234 | air | asphere |
| 6 | 1.74196 | 0.451 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.5714 | 0.229 | air | asphere |
| 8 | 1.76133 | 0.282 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.8484 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.361 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.01514 | -4.79225E-02 | -1.45656E-02 | -1.55471E+00 | 4.67042E+00 | -7.15703E+00 | 0 | 0 |
| 3 | -1 | -2.83843E-01 | -7.45977E-02 | -1.04824E+00 | 2.98407E+00 | -3.34234E+00 | 0 | 0 |
| 4 | -0.000440021 | -4.2571E-01 | 3.72018E-01 | 1.75835E+00 | 4.61533E-01 | -3.9688E+00 | -1.3139E+00 | 4.39877E+00 |
| 5 | 11.5822 | -6.17189E-01 | 9.04431E-01 | -4.41385E-02 | 1.65044E-01 | 1.13925E-01 | -2.41253E-01 | -1.38808E-01 |
| 6 | -8.6895 | -1.15411E-01 | 8.87996E-02 | -5.53432E-02 | -1.76363E-02 | 1.08432E-02 | 1.04334E-02 | -4.51965E-03 |
| 7 | -20 | 3.22431E-01 | -2.50108E-01 | 5.25556E-02 | 4.99744E-03 | -2.69277E-03 | -1.23635E-03 | 4.72854E-04 |
| 8 | -19.5743 | -2.00623E-01 | 1.42096E-01 | -2.53854E-02 | -1.5269E-02 | -4.33976E-04 | 8.6929E-04 | 3.13089E-04 |
| 9 | -4.86793 | -2.11368E-01 | 1.22779E-01 | -4.63015E-02 | 5.25005E-03 | 1.22053E-03 | -9.72234E-04 | 1.9488E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.41 | mm | 0.0193 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.75 | mm | 0.022 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.38 | mm | 0.027 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
