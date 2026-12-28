# Miniature camera lens, 5 elements, 3.41 mm, f/1.8

- lens: US10996437B2/table-37
- source: US10996437B2
- example: Table 37, TABLE-US-00037 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.41
- f_number: 1.8
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.41 mm at f/1.8, with a half field
of 43.4 degrees.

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
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1909 | air | stop in the patent, stop |
| 2 | 1.9271 | 0.5805 | 1.546 / 56.11 | 1 in the patent, element 1, asphere |
| 3 | -8.4697 | 0.0526 | air | 2 in the patent, asphere |
| 4 | 8.6447 | 0.3 | 1.666 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 2.2445 | 0.2397 | air | 4 in the patent, asphere |
| 6 | 10.9157 | 0.4776 | 1.546 / 56.11 | 5 in the patent, element 3, asphere |
| 7 | -13.8626 | 0.4285 | air | 6 in the patent, asphere |
| 8 | -7.2832 | 0.7279 | 1.536 / 55.77 | 7 in the patent, element 4, asphere |
| 9 | -0.815 | 0.0791 | air | 8 in the patent, asphere |
| 10 | -18.5382 | 0.4381 | 1.546 / 56.11 | 9 in the patent, element 5, asphere |
| 11 | 0.8021 | 0.8991 | air | 10 in the patent, asphere |
| 12 | infinity | 0.2069 | 1.517 / 64.17 | 11 in the patent |
| 13 | infinity | 0.07 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.7545 | 6.0069E-03 | 1.6784E-01 | -1.2415E+00 | 4.7729E+00 | -1.1625E+01 | 1.7754E+01 | -1.6555E+01 |
| 3 | -98.3028 | -8.07E-02 | 2.6162E-01 | -2.491E-01 | -1.8014E+00 | 7.5359E+00 | -1.4309E+01 | 1.5077E+01 |
| 4 | 61.5837 | -1.0784E-01 | 5.462E-01 | -1.0807E+00 | 2.1444E-01 | 4.6725E+00 | -1.314E+01 | 1.77E+01 |
| 5 | 0.7448 | -1.075E-01 | 2.9853E-01 | -4.622E-01 | 9.961E-01 | -3.9322E+00 | 1.1357E+01 | -1.8479E+01 |
| 6 | 86.1136 | -2.2934E-01 | 1.1405E+00 | -9.203E+00 | 4.5162E+01 | -1.3914E+02 | 2.6925E+02 | -3.1754E+02 |
| 7 | 60.6968 | -8.9659E-02 | -2.0145E-01 | 1.1124E+00 | -4.3707E+00 | 1.0305E+01 | -1.5111E+01 | 1.3481E+01 |
| 8 | 25.3624 | 8.3968E-03 | 3.0137E-02 | -1.6752E-01 | 6.8817E-02 | 2.3315E-01 | -3.9035E-01 | 2.6107E-01 |
| 9 | -4.6194 | -6.7394E-02 | 5.4299E-02 | -7.841E-02 | 4.9968E-02 | 2.1714E-02 | -3.6314E-02 | 1.5859E-02 |
| 10 | -44.7564 | -8.2444E-02 | -1.5142E-01 | 1.9649E-01 | -1.0273E-01 | 3.1704E-02 | -6.3052E-03 | 8.0183E-04 |
| 11 | -6.0428 | -1.0531E-01 | 4.1536E-02 | -8.8601E-03 | -9.076E-04 | 1.1907E-03 | -3.6582E-04 | 5.8046E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 8.6032E+00 | -1.9111E+00 |
| 3 | -8.4736E+00 | 1.9748E+00 |
| 4 | -1.2367E+01 | 3.5618E+00 |
| 5 | 1.5732E+01 | -5.4139E+00 |
| 6 | 2.0807E+02 | -5.7681E+01 |
| 7 | -6.7263E+00 | 1.4535E+00 |
| 8 | -8.2819E-02 | 1.0439E-02 |
| 9 | -3.0879E-03 | 2.3255E-04 |
| 10 | -5.942E-05 | 1.9408E-06 |
| 11 | -4.7651E-06 | 1.5895E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0136 | printed | TABLE-US-00037 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00037 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.64 | mm | 0.0371 | printed | TABLE-US-00037 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.26 | mm | 0.0901 | printed | TABLE-US-00037 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00037 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.4 | mm | 0.051 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
