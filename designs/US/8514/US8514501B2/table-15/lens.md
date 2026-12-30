# Miniature camera lens, 5 elements, 3.27 mm, f/2.8

- lens: US8514501B2/table-15
- source: US8514501B2
- example: Table 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.27
- f_number: 2.8
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.27 mm at f/2.8, with a half field
of 33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.112 | air | stop |
| 2 | 1.33012 | 0.533 | 1.535 / 56.3 | element 1, asphere |
| 3 | -3.4286 | 0.068 | air | asphere |
| 4 | -1.9618 | 0.24 | 1.614 / 25.6 | element 2, asphere |
| 5 | -28.9687 | 0.292 | air | asphere |
| 6 | 22.4719 | 0.24 | 1.583 / 30.2 | element 3, asphere |
| 7 | 8.1825 | 0.281 | air | asphere |
| 8 | -1.74257 | 0.59 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.79646 | 0.208 | air | asphere |
| 10 | 7.8619 | 0.415 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.95035 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.63822 | 3.86548E-01 | -7.32756E-01 | 1.40021E+00 | -2.26714E+00 | 2.99136E-01 | 1.89622E-01 | 0 |
| 3 | -21.442 | -5.82201E-02 | -3.73868E-01 | 1.71368E-01 | -5.88116E-01 | -2.4912E+00 | 1.41639E+00 | 0 |
| 4 | -9.13381 | 8.25835E-02 | -3.43371E-01 | 7.35777E-01 | -3.5906E+00 | 5.14231E+00 | -4.51671E+00 | 0 |
| 5 | -30 | 5.97502E-02 | -3.01626E-01 | 1.23716E+00 | -3.40825E+00 | 2.9154E+00 | -1.14527E+00 | 0 |
| 6 | -30 | -7.34152E-01 | 8.22841E-01 | -4.79086E+00 | 1.12293E+01 | -9.84283E+00 | 0 | 0 |
| 7 | -2.74808 | -4.88822E-01 | 8.65238E-01 | -3.33642E+00 | 8.03414E+00 | -9.83531E+00 | 6.63131E+00 | -2.04704E+00 |
| 8 | -11.6251 | -2.59046E-01 | 5.2326E-01 | -1.19947E+00 | 1.41969E+00 | -5.13982E-01 | -1.1281E-01 | 0 |
| 9 | -3.67583 | -3.74086E-01 | 4.72975E-01 | -5.72218E-01 | 4.20335E-01 | -1.04367E-01 | 0 | 0 |
| 10 | 0 | -3.4967E-01 | 1.49778E-01 | -1.24644E-02 | -3.23584E-02 | 2.47749E-02 | -5.18055E-03 | 0 |
| 11 | -6.01808 | -2.20257E-01 | 1.51627E-01 | -8.56666E-02 | 3.06676E-02 | -6.25686E-03 | 5.50505E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.27 | mm | 0.0131 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.44 | mm | 0.0275 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -22.19 | mm | 0.178 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.25 | mm | 0.018 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.07 | mm | 0.0166 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
