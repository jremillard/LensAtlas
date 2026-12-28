# Miniature camera lens, 6 elements, 2.67 mm, f/2.45

- lens: US8390940B2/embodiment-9
- source: US8390940B2
- example: Embodiment 9, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.67
- f_number: 2.45
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.67 mm at f/2.45, with a
half field of 39.6 degrees.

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
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.13574 | 0.332 | 1.544 / 55.9 | element 1, asphere |
| 3 | -24.5123 | 0.054 | air | asphere |
| 4 | -9.2376 | 0.188 | 1.633 / 23.4 | element 2, asphere |
| 5 | 6.7896 | 0.123 | air | asphere |
| 6 | -19.3896 | 0.2 | 1.634 / 23.8 | element 3, asphere |
| 7 | 4.2199 | 0.08 | air | asphere |
| 8 | 1.68073 | 0.214 | 1.583 / 30.2 | element 4, asphere |
| 9 | 1.8709 | 0.23 | air | asphere |
| 10 | -4.1017 | 0.399 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.84884 | 0.37 | air | asphere |
| 12 | -6.2874 | 0.2 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.08831 | 0.3 | air | asphere |
| 14 | infinity | 0.242 | 1.517 / 64.2 |  |
| 15 | infinity | 0.269 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.599614 | 3.31753E-02 | -6.08529E-02 | -4.35372E-03 | -3.01361E-01 | -6.71808E-01 | 0 | 0 |
| 3 | -30 | -3.2162E-02 | -5.17978E-02 | 0 | 0 | 0 | 0 | 0 |
| 4 | 1 | -1.20424E-02 | 8.68068E-02 | 0 | 0 | 0 | 0 | 0 |
| 5 | -66.2947 | -1.49255E-01 | -4.31877E-01 | 3.14797E-01 | -2.27756E+00 | 2.98465E+00 | 0 | 0 |
| 6 | -90 | -1.82932E-01 | -9.17964E-01 | 2.8792E-01 | 1.24187E+00 | 1.15659E+00 | 0 | 0 |
| 7 | 30.3452 | -1.0744E-01 | -8.50076E-02 | 2.95039E-01 | -5.58944E-02 | 9.56404E-01 | 0 | 0 |
| 8 | -22.0284 | -9.1656E-02 | -6.38013E-02 | 1.95004E-01 | 3.38471E-02 | -6.55069E-01 | 0 | 0 |
| 9 | -19.9964 | -1.1983E-01 | -3.89992E-02 | 4.51386E-02 | 3.70288E-02 | -5.36861E-02 | 0 | 0 |
| 10 | 15.828 | -4.95977E-03 | -3.22859E-02 | 1.4413E+00 | -5.42536E+00 | 9.01915E+00 | -7.63461E+00 | 2.6945E+00 |
| 11 | -3.02824 | -1.03054E-01 | 9.16833E-02 | 6.31677E-01 | -6.40849E-01 | -1.61808E-01 | 3.66909E-01 | -1.05276E-01 |
| 12 | -6.89203 | -4.89512E-01 | 7.23507E-01 | -6.39357E-01 | 3.83154E-01 | -1.46306E-01 | 3.14887E-02 | -2.88545E-03 |
| 13 | -8.84713 | -3.25473E-01 | 3.57829E-01 | -3.10111E-01 | 1.77159E-01 | -6.43948E-02 | 1.31043E-02 | -1.11644E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.67 | mm | 0.0107 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.16 | mm | 0.0493 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.45 | mm | 0.0436 | printed | TABLE-US-00025 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.04 | mm | 0.16 | printed | TABLE-US-00025 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.89 | mm | 0.0151 | printed | TABLE-US-00025 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.69 | mm | 0.0135 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
