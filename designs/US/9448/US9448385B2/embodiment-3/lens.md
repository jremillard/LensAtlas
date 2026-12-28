# Miniature camera lens, 6 elements, 4.2 mm, f/1.95

- lens: US9448385B2/embodiment-3
- source: US9448385B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 1.95
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.2 mm at f/1.95, with a half field
of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.347 | air | stop |
| 2 | 1.785 | 0.674 | 1.555 / 55 | element 1, asphere |
| 3 | -39.418 | 0.05 | air | asphere |
| 4 | -30.637 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.076 | 0.435 | air | asphere |
| 6 | 8.687 | 0.452 | 1.544 / 55.9 | element 3, asphere |
| 7 | 23.668 | 0.266 | air | asphere |
| 8 | -3.318 | 0.818 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.472 | 0.084 | air | asphere |
| 10 | 4.398 | 0.491 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.984 | 0.533 | air | asphere |
| 12 | 3.781 | 0.38 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.717 | 0.45 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.23844 | -9.1252E-03 | 3.7848E-02 | -9.3962E-02 | 1.0478E-01 | -5.4324E-02 | 6.5871E-03 | 0 |
| 3 | -20 | -2.8357E-03 | -6.2486E-02 | 2.5994E-01 | -3.6212E-01 | 2.0131E-01 | -3.9631E-02 | 0 |
| 4 | -20 | -2.7797E-02 | -1.2425E-02 | 2.9849E-01 | -4.9024E-01 | 3.1762E-01 | -6.9039E-02 | 0 |
| 5 | -16.868 | -2.6838E-03 | 3.8604E-02 | 5.9545E-02 | -1.4047E-01 | 1.0635E-01 | -1.5642E-02 | 0 |
| 6 | -1 | -1.4969E-01 | 2.3493E-01 | -1.035E+00 | 2.1863E+00 | -2.6065E+00 | 1.6127E+00 | -3.9106E-01 |
| 7 | -1 | -8.6535E-02 | 1.2426E-01 | -3.6649E-01 | 5.3949E-01 | -4.5498E-01 | 2.0548E-01 | -3.6662E-02 |
| 8 | -4.8377 | 1.1427E-02 | 5.3795E-02 | -4.2022E-02 | 1.4889E-02 | -2.0174E-03 | 0 | 0 |
| 9 | -2.5558 | 1.1754E-02 | -9.0493E-03 | 1.8853E-03 | 1.8151E-02 | -1.3571E-02 | 3.6826E-03 | -3.5814E-04 |
| 10 | 0.43237 | -7.8643E-02 | 1.8682E-02 | -1.0607E-02 | 2.0294E-03 | -1.3497E-04 | 0 | 0 |
| 11 | -10.921 | -3.9241E-02 | 7.1215E-04 | 3.6829E-03 | -3.2805E-03 | 1.1341E-03 | -1.6797E-04 | 9.0546E-06 |
| 12 | -19.88 | -2.0851E-01 | 8.861E-02 | -2.3733E-02 | 4.8646E-03 | -6.9432E-04 | 5.7587E-05 | -2.0537E-06 |
| 13 | -7.1108 | -1.2166E-01 | 5.0973E-02 | -1.6587E-02 | 4.0264E-03 | -6.2006E-04 | 5.1314E-05 | -1.7201E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.61 | mm | 0.0449 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.96 | mm | 0.2 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.28 | mm | 0.0342 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.7 | mm | 0.0536 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.18 | mm | 0.0494 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
