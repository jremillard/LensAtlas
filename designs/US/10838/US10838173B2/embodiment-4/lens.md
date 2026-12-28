# Miniature camera lens, 7 elements, 3.99 mm, f/1.7

- lens: US10838173B2/embodiment-4
- source: US10838173B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.99
- f_number: 1.7
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 3.99 mm at f/1.7, with a half field of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.416 | air | stop |
| 2 | 1.786 | 0.631 | 1.545 / 56 | element 1, asphere |
| 3 | 26.276 | 0.05 | air | asphere |
| 4 | 10.814 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.375 | 0.296 | air | asphere |
| 6 | 4.334 | 0.26 | 1.66 / 20.4 | element 3, asphere |
| 7 | 3.206 | 0.054 | air | asphere |
| 8 | infinity | 0.044 | air |  |
| 9 | 8.485 | 0.566 | 1.544 / 56 | element 4, asphere |
| 10 | -3.564 | 0.229 | air | asphere |
| 11 | -1.135 | 0.32 | 1.576 / 30.8 | element 5, asphere |
| 12 | -1.82 | 0.035 | air | asphere |
| 13 | 1.8 | 0.485 | 1.569 / 39.3 | element 6, asphere |
| 14 | 5.355 | 0.425 | air | asphere |
| 15 | 122.166 | 0.34 | 1.53 / 46.7 | element 7, asphere |
| 16 | 1.972 | 0.5 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.26591 | 2.9567E-03 | 8.8745E-03 | -1.6682E-02 | 1.7846E-02 | -8.5366E-03 | 0 | 0 |
| 3 | -90 | -5.2167E-02 | 1.138E-01 | -1.2717E-01 | 6.4349E-02 | -1.256E-02 | 0 | 0 |
| 4 | -64.466 | -8.9699E-02 | 1.8913E-01 | -2.2322E-01 | 1.3138E-01 | -2.6985E-02 | 0 | 0 |
| 5 | -6.609 | -6.4482E-02 | 1.2435E-01 | -2.1096E-01 | 1.5943E-01 | -5.0198E-02 | 0 | 0 |
| 6 | -55.971 | -8.1028E-02 | 1.0467E-03 | -1.4697E-01 | 1.1643E-01 | -2.8405E-02 | 0 | 0 |
| 7 | -18.386 | -1.3381E-01 | 2.196E-01 | -6.3599E-01 | 9.0131E-01 | -5.9417E-01 | 1.4817E-01 | 0 |
| 9 | 28.625 | -1.3417E-01 | 1.9118E-01 | -5.0695E-01 | 8.1802E-01 | -5.7692E-01 | 1.421E-01 | 0 |
| 10 | -71.11 | -1.7719E-01 | 2.2246E-01 | -3.2705E-01 | 3.5118E-01 | -1.7555E-01 | 1.2374E-02 | 8.688E-03 |
| 11 | -7.1158 | 1.8688E-02 | -7.9376E-02 | 1.5406E-01 | -1.2072E-01 | 4.4355E-02 | -1.2442E-02 | 0 |
| 12 | -13.323 | -1.1615E-01 | 8.3932E-02 | 1.5727E-02 | -3.75E-02 | 1.4389E-02 | -1.6963E-03 | 0 |
| 13 | -11.249 | -7.0045E-03 | -1.138E-01 | 6.9597E-02 | -6.2686E-05 | -2.2126E-02 | 9.5411E-03 | -1.2031E-03 |
| 14 | -41.32 | 1.1758E-01 | -2.7359E-01 | 2.1219E-01 | -9.681E-02 | 2.5818E-02 | -3.5989E-03 | 1.983E-04 |
| 15 | 90 | -1.5458E-01 | -4.4241E-02 | 6.526E-02 | -2.19E-02 | 3.4991E-03 | -2.8389E-04 | 9.7932E-06 |
| 16 | -0.67717 | -2.3409E-01 | 8.9372E-02 | -2.204E-02 | 3.4649E-03 | -3.541E-04 | 1.9517E-05 | -2.6592E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.99 | mm | 0.016 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.49 | mm | 0.0279 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.78 | mm | 0.0622 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.54 | mm | 0.164 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.69 | mm | 0.0375 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.31 | mm | 0.0505 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.54 | mm | 0.0363 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.78 | mm | 0.0302 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
