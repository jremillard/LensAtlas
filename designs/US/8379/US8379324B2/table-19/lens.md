# Miniature camera lens, 5 elements, 4.2 mm, f/2.4

- lens: US8379324B2/table-19
- source: US8379324B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.4
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.2 mm at f/2.4, with a half field of
34.1 degrees.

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
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.28 | air | stop |
| 2 | 1.50574 | 0.582 | 1.544 / 55.9 | element 1, asphere |
| 3 | 24.0964 | 0.109 | air | asphere |
| 4 | -18.5323 | 0.258 | 1.634 / 23.8 | element 2, asphere |
| 5 | 5.0026 | 0.527 | air | asphere |
| 6 | -5.0663 | 0.296 | 1.634 / 23.8 | element 3, asphere |
| 7 | -43.4783 | 0.294 | air | asphere |
| 8 | -168.8916 | 0.878 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.18925 | 0.6 | air | asphere |
| 10 | -1.05897 | 0.352 | 1.544 / 55.9 | element 5, asphere |
| 11 | -11.4548 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.234 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.46936 | 2.48853E-02 | 4.08792E-02 | -3.7901E-02 | 4.11034E-02 | 1.67658E-02 | -2.82099E-02 | 0 |
| 3 | -1 | 1.69853E-02 | -1.80144E-02 | 8.85295E-02 | -1.17837E-01 | -6.44208E-02 | 3.89946E-02 | 0 |
| 4 | 3 | 7.74706E-03 | 2.86908E-02 | -7.51977E-02 | 2.07031E-02 | -1.19308E-01 | 5.95103E-02 | 0 |
| 5 | -1 | 2.35454E-02 | 1.16717E-02 | 9.37992E-03 | -6.69673E-02 | -2.93589E-02 | 9.29812E-02 | 0 |
| 6 | -10.4289 | -2.65798E-01 | 3.40106E-02 | -1.06362E-01 | 3.444E-02 | -4.71228E-04 | 1.0803E-02 | 0 |
| 7 | -1 | -2.30672E-01 | 8.97416E-02 | -7.5848E-02 | 5.60688E-02 | -2.76063E-02 | 1.76742E-02 | 0 |
| 8 | -1 | -9.92656E-02 | 4.67196E-02 | 1.34449E-02 | -1.7106E-02 | 6.39548E-03 | -1.09595E-03 | 0 |
| 9 | -0.774878 | 5.1061E-02 | -1.44127E-02 | 3.48387E-02 | -1.17268E-02 | 1.10625E-03 | -3.19965E-05 | 0 |
| 10 | -1.62472 | 1.17135E-01 | -4.48627E-02 | 7.79041E-03 | -5.61845E-04 | 6.85778E-05 | -4.5859E-06 | -1.09314E-06 |
| 11 | -1 | 2.99395E-02 | -1.6652E-02 | 2.3089E-03 | 1.00768E-06 | -2.74264E-05 | -2.08896E-06 | 6.45068E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.19 | mm | 0.0495 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.07 | mm | 0.0726 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.17 | mm | 0.0174 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
