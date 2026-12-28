# Miniature camera lens, 6 elements, 3.76 mm, f/2.05

- lens: US9348117B1/embodiment-3
- source: US9348117B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 2.05
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.76 mm at f/2.05, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.313 | air | stop |
| 2 | 1.502 | 0.532 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.838 | 0.116 | air | asphere |
| 4 | 5.266 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.365 | 0.304 | air | asphere |
| 6 | 18.265 | 0.375 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.45 | 0.342 | air | asphere |
| 8 | -0.854 | 0.335 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.359 | 0.035 | air | asphere |
| 10 | 1.507 | 0.503 | 1.544 / 55.9 | element 5, asphere |
| 11 | 6.181 | 0.396 | air | asphere |
| 12 | -3.947 | 0.355 | 1.544 / 55.9 | element 6, asphere |
| 13 | 4.27 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.454 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.06487 | 5.5904E-03 | -1.366E-02 | 2.0016E-01 | -6.1001E-01 | 8.1947E-01 | -4.1429E-01 | 0 |
| 3 | 23.478 | -1.0659E-01 | 2.3805E-01 | -6.0309E-01 | 1.1522E+00 | -1.2524E+00 | 4.5672E-01 | 0 |
| 4 | -88.638 | -1.6692E-01 | 2.7219E-01 | -2.4679E-01 | -2.2958E-01 | 1.3294E+00 | -2.1429E+00 | 1.0999E+00 |
| 5 | -9.797 | -8.1225E-02 | 2.1244E-01 | -2.4575E-01 | 3.687E-01 | -4.6072E-01 | 2.5826E-01 | 0 |
| 6 | 17.46 | -1.0389E-01 | 4.806E-02 | -6.6034E-01 | 1.9391E+00 | -3.083E+00 | 2.7899E+00 | -9.9719E-01 |
| 7 | 5.7478 | 2.1986E-02 | -1.5098E-01 | 1.1207E-01 | 2.8355E-02 | -3.6024E-02 | 4.2908E-02 | 0 |
| 8 | -4.7023 | -2.6241E-02 | -1.5707E-01 | 4.7957E-01 | -3.3465E-01 | 5.7402E-03 | 7.8773E-02 | -2.6829E-02 |
| 9 | -0.87868 | 4.8544E-02 | -8.243E-02 | 2.2849E-01 | -1.4461E-01 | 3.2583E-02 | -1.9232E-03 | 0 |
| 10 | -13.672 | -4.0903E-02 | -1.3081E-01 | 1.8052E-01 | -1.383E-01 | 5.4094E-02 | -9.7233E-03 | 6.2408E-04 |
| 11 | -5.3386 | 2.5311E-02 | -1.7478E-01 | 1.7865E-01 | -1.0812E-01 | 3.775E-02 | -6.8582E-03 | 4.9958E-04 |
| 12 | 0.6977 | -9.091E-02 | 4.531E-02 | -1.2802E-02 | 5.1967E-03 | -1.5726E-03 | 2.3486E-04 | -1.3291E-05 |
| 13 | 1.1387 | -1.6603E-01 | 9.751E-02 | -4.9686E-02 | 1.7677E-02 | -3.8989E-03 | 4.6133E-04 | -2.1973E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.93 | mm | 0.0554 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.37 | mm | 0.043 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.85 | mm | 0.0388 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.53 | mm | 0.0282 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.71 | mm | 0.0297 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
