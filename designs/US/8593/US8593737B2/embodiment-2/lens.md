# Miniature camera lens, 5 elements, 6.03 mm, f/2.85

- lens: US8593737B2/embodiment-2
- source: US8593737B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.03
- f_number: 2.85
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 6.03 mm at f/2.85, with a
half field of 33 degrees.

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
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.16811 | 0.859 | 1.64 / 23.3 | element 1, asphere |
| 2 | 2.41242 | 0.364 | air | asphere |
| 3 | infinity | 0.214 | air | stop |
| 4 | 16.446 | 0.986 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.3815 | 1.059 | air | asphere |
| 6 | -3.5145 | 1.008 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.08088 | 0.463 | air | asphere |
| 8 | -0.82974 | 0.911 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.88536 | 0.05 | air | asphere |
| 10 | 2.48805 | 1.835 | 1.544 / 55.9 | element 5, asphere |
| 11 | 100 | 1.7 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 1.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.368955 | -1.11117E-03 | -5.58797E-04 | 4.30973E-04 | 2.92763E-05 | 0 | 0 |
| 2 | 2.91966 | -1.84047E-02 | -2.48909E-02 | 2.09675E-02 | -1.38501E-02 | 0 | 0 |
| 4 | -51.7295 | -1.83752E-02 | -1.05604E-02 | 6.57801E-03 | -2.72368E-04 | -5.56801E-04 | 0 |
| 5 | 1 | -2.44173E-02 | -3.58852E-03 | 2.85837E-04 | -2.5713E-04 | -2.20935E-06 | 7.0619E-05 |
| 6 | 1 | -1.69985E-02 | -6.23922E-04 | -5.26599E-04 | 2.6038E-04 | 0 | 0 |
| 7 | -0.201092 | -3.55014E-03 | -1.32961E-03 | 1.80508E-04 | -2.76032E-05 | 0 | 0 |
| 8 | -1.85204 | -4.04515E-02 | 9.97271E-03 | -8.03283E-04 | 0 | 0 | 0 |
| 9 | -0.982221 | 1.2064E-02 | -1.12264E-03 | 2.01653E-04 | 9.03066E-06 | -3.64227E-06 | 1.61756E-07 |
| 10 | -7.46359 | -1.03691E-03 | 2.77277E-04 | -1.73485E-04 | 1.94778E-05 | -9.55273E-07 | 0 |
| 11 | 1 | 9.2706E-04 | -4.3223E-04 | -4.30777E-05 | 6.32881E-06 | -2.80552E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.03 | mm | 0.0241 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -28.41 | mm | 0.227 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.25 | mm | 0.042 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.51 | mm | 0.0601 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.49 | mm | 0.0279 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.66 | mm | 0.0373 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
