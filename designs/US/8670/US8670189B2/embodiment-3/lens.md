# Miniature camera lens, 4 elements, 2.77 mm, f/2.7

- lens: US8670189B2/embodiment-3
- source: US8670189B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.77
- f_number: 2.7
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.77 mm at f/2.7, with a
half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.034 | air | stop |
| 2 | 1.43349 | 0.416 | 1.544 / 55.9 | element 1, asphere |
| 3 | -66.9674 | 0.455 | air | asphere |
| 4 | -1.10785 | 0.266 | 1.65 / 21.4 | element 2, asphere |
| 5 | -2.34351 | 0.188 | air | asphere |
| 6 | 9.7628 | 0.607 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.02425 | 0.07 | air | asphere |
| 8 | 1.45531 | 0.3 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.61067 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.41126 | -1.15519E-02 | -1.72412E-01 | 1.79664E-02 | -1.23058E+00 | 6.12088E-02 | 0 | 0 |
| 3 | -1 | -2.13068E-01 | -1.97363E-01 | -7.10262E-01 | 1.02415E+00 | -1.26662E+00 | 0 | 0 |
| 4 | -0.14106 | -3.52492E-01 | 3.0335E-01 | 1.29379E+00 | 4.04225E-01 | -3.11991E+00 | 8.49867E-01 | 2.02877E+00 |
| 5 | 2.48501 | -3.32049E-01 | 5.2917E-01 | 2.48759E-01 | 5.69348E-02 | -1.7967E-02 | 7.05101E-03 | -2.2447E-01 |
| 6 | -13.5765 | 3.75564E-02 | -3.07716E-02 | -7.381E-03 | 2.32895E-03 | 4.88634E-03 | 3.38168E-03 | -1.97695E-03 |
| 7 | -8.52026 | 1.30884E-01 | -7.44833E-02 | -9.99408E-03 | 4.49018E-03 | 2.24452E-03 | 9.1013E-04 | 2.97837E-04 |
| 8 | -2.44497 | -3.39686E-01 | 8.39754E-02 | 2.27408E-02 | -1.80272E-02 | -1.07524E-02 | -8.12275E-04 | 3.46998E-03 |
| 9 | -4.04033 | -2.085E-01 | 8.94712E-02 | -3.06496E-02 | 2.35864E-03 | 9.36178E-04 | -4.12665E-04 | 7.1232E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.77 | mm | 0.0111 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.53 | mm | 0.0282 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.74 | mm | 0.0139 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.21 | mm | 0.0177 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
