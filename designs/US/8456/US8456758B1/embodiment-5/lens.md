# Miniature camera lens, 5 elements, 3.75 mm, f/2.45

- lens: US8456758B1/embodiment-5
- source: US8456758B1
- example: Embodiment 5, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.45
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.75 mm at f/2.45, with a half field
of 36.3 degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.102 | air | stop |
| 2 | 1.93201 | 0.615 | 1.535 / 56.3 | element 1, asphere |
| 3 | -5.2427 | 0.159 | air | asphere |
| 4 | -3.4557 | 0.258 | 1.65 / 21.4 | element 2, asphere |
| 5 | -14.9925 | 0.399 | air | asphere |
| 6 | -1.74007 | 0.271 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.32016 | 0.174 | air | asphere |
| 8 | -1.60003 | 0.706 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.26009 | 0.087 | air | asphere |
| 10 | 3.4022 | 0.78 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.05118 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.443 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.39094 | 1.34523E-03 | -7.57016E-02 | 3.87888E-02 | -1.64485E-01 | 0 | 0 | 0 |
| 3 | -37.5042 | -1.48379E-01 | -7.33273E-02 | 7.93494E-02 | -8.93457E-02 | 0 | 0 | 0 |
| 4 | -6.89186 | 2.0783E-03 | 3.20407E-02 | 3.11904E-02 | 0 | 0 | 0 | 0 |
| 5 | -31.7808 | 7.88374E-02 | 5.56152E-02 | -9.34118E-04 | 0 | 0 | 0 | 0 |
| 6 | 0.961018 | -7.55694E-02 | 1.06426E-01 | 1.72349E-01 | -5.7534E-02 | 0 | 0 | 0 |
| 7 | -1.57721 | 1.25435E-02 | 5.43574E-02 | 1.07427E-02 | 2.05248E-02 | 0 | 0 | 0 |
| 8 | 0.560463 | 3.02684E-01 | -1.83743E-01 | 1.14429E-01 | -5.20961E-02 | 1.69204E-02 | 0 | 0 |
| 9 | -1.09862 | 7.2842E-02 | -3.22849E-03 | 5.65453E-03 | -9.67698E-03 | 8.076E-03 | -2.73625E-03 | 2.35647E-04 |
| 10 | -63.1444 | -1.28932E-01 | 6.30537E-02 | -1.38153E-02 | 1.63678E-03 | -1.00315E-04 | 5.96721E-07 | 0 |
| 11 | -5.35693 | -6.17981E-02 | 2.21665E-02 | -5.15511E-03 | 6.94174E-04 | -4.85476E-05 | 1.31354E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.72 | mm | 0.0218 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.35 | mm | 0.0668 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.44 | mm | 0.0515 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.24 | mm | 0.0259 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
