# Miniature camera lens, 5 elements, 2.8 mm, f/2.45

- lens: USRE46747E/embodiment-7
- source: USRE46747E
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.45
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.8 mm at f/2.45, with a half field of
38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.11989 | 0.426 | 1.544 / 55.9 | element 1, asphere |
| 2 | -5.8212 | -0.023 | air | asphere |
| 3 | infinity | 0.052 | air | stop |
| 4 | -26.0898 | 0.23 | 1.607 / 28.6 | element 2, asphere |
| 5 | 1.84281 | 0.202 | air | asphere |
| 6 | 4.1445 | 0.263 | 1.544 / 55.9 | element 3, asphere |
| 7 | 12.3081 | 0.308 | air | asphere |
| 8 | -1.25558 | 0.281 | 1.607 / 26.6 | element 4, asphere |
| 9 | -1.6974 | 0.03 | air | asphere |
| 10 | 1.20578 | 0.63 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.03595 | 0.4 | air | asphere |
| 12 | infinity | 0.15 | 1.516 / 64.1 |  |
| 13 | infinity | 0.354 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.489422 | -4.78999E-02 | 6.66855E-02 | -1.21705E+00 | 1.43194E+00 | -2.11137E+00 | 6.59418E-01 | 0 |
| 2 | -1 | -2.5494E-01 | 1.32984E+00 | -3.89996E+00 | 3.47957E+00 | -4.24481E-01 | -1.61826E-01 | 0 |
| 4 | 0 | -1.94436E-01 | 2.6646E+00 | -6.65036E+00 | 7.47017E+00 | -4.21842E-01 | 2.70839E-01 | 0 |
| 5 | 1.47669 | -1.12985E-01 | 1.58624E+00 | -2.91786E+00 | 3.51316E+00 | -1.72993E-01 | 1.9208E-01 | 0 |
| 6 | -3.17412 | -3.85344E-01 | 8.02814E-02 | 1.13524E+00 | -7.14912E-01 | -3.03682E+00 | 5.86777E+00 | -3.70015E+00 |
| 7 | -1 | -1.73728E-01 | -5.35306E-01 | 1.10409E+00 | -3.78156E-02 | -4.14795E-02 | -6.63675E-01 | 0 |
| 8 | -20.0369 | 2.59742E-01 | -1.44905E+00 | 1.65899E+00 | -1.00404E+00 | 3.05325E-01 | -1.76754E-01 | 7.54633E-02 |
| 9 | -0.333565 | 3.01686E-01 | -5.22751E-01 | 1.1212E-01 | 3.82854E-01 | -8.90255E-02 | -3.15349E-01 | 1.67192E-01 |
| 10 | -16.2425 | -3.62768E-01 | 1.90515E-01 | -5.2952E-02 | 9.38154E-03 | 4.86369E-03 | -3.22899E-03 | 5.03307E-04 |
| 11 | -7.88149 | -1.64726E-01 | 8.05776E-02 | -3.72522E-02 | 1.00866E-02 | -2.07221E-03 | 2.57944E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.76 | mm | 0.0141 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.83 | mm | 0.0226 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.35 | mm | 0.0908 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.46 | mm | 0.0837 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 44 | mm | 0.352 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `f_element5` (calculated 46.9343): printed 44 vs 46.9 from the table; very weak
  element, sensitive to rounding of radii and index.
