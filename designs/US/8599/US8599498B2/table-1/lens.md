# Miniature camera lens, 5 elements, 4.78 mm, f/2.9

- lens: US8599498B2/table-1
- source: US8599498B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: 2.9
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
taking". It has 5 elements and 10 aspheric surfaces. The focal length is 4.78 mm at f/2.9, with a
half field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.203828 | 0.706 | 1.535 / 56.3 | element 1, asphere |
| 2 | 31.331598 | 0.07 | air | asphere |
| 3 | 1.575561 | 0.3 | 1.633 / 23.4 | element 2, asphere |
| 4 | 0.890856 | 0.348 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | 66.628969 | 0.968 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.786499 | 0.509 | air | asphere |
| 8 | 4.388489 | 0.37 | 1.633 / 23.4 | element 4, asphere |
| 9 | 4.274937 | 0.721 | air | asphere |
| 10 | -2.513132 | 0.547 | 1.535 / 56.3 | element 5, asphere |
| 11 | -11.066002 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.681 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.681086 | -1.01218E-02 | -7.13779E-03 | 1.86517E-03 | 2.5371E-04 | -2.32282E-04 | 0 | 0 |
| 2 | -31.6681 | -5.50419E-04 | 5.83197E-03 | -7.80844E-03 | 2.12627E-03 | -2.13953E-04 | 0 | 0 |
| 3 | -0.187112 | -7.24541E-02 | 6.33101E-02 | -4.78058E-02 | 6.31701E-03 | -1.32038E-02 | 0 | 0 |
| 4 | -0.0219571 | -1.55045E-01 | 2.16154E-02 | 7.19784E-03 | -1.32792E-01 | 8.10358E-02 | 0 | 0 |
| 6 | 120 | -1.91673E-02 | -2.39311E-01 | 9.41683E-01 | -1.92252E+00 | 1.53268E+00 | 0 | 0 |
| 7 | -1.07655 | -1.5714E-01 | -2.17454E-02 | 7.66613E-02 | -1.28179E-01 | 2.89633E-02 | 0 | 0 |
| 8 | -57.3216 | -1.15887E-01 | -6.73354E-02 | 7.92935E-02 | -1.92935E-02 | -1.69411E-02 | 7.05214E-03 | 0 |
| 9 | 2.81429 | -1.01651E-01 | -3.10697E-02 | 7.12996E-02 | -4.41509E-02 | 1.24805E-02 | -1.39444E-03 | 0 |
| 10 | 0.0650563 | 3.70497E-03 | -9.8445E-03 | 7.54775E-03 | -1.44987E-03 | 9.00981E-05 | 1.95454E-05 | -6.40712E-06 |
| 11 | 13.6806 | -5.10187E-02 | 2.87925E-03 | -1.13492E-03 | 2.36065E-04 | -3.62441E-05 | -9.46202E-06 | 4.49099E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0191 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 992.35 | mm | 7.94 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.22 | mm | 0.0498 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
