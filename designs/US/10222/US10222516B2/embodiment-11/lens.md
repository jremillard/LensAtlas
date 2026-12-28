# Miniature camera lens, 6 elements, 4.06 mm, f/1.89

- lens: US10222516B2/embodiment-11
- source: US10222516B2
- example: Embodiment 11, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.06
- f_number: 1.89
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Light blocking sheet, light
blocking element, optical element, imaging lens assembly and lens module". It has 6 elements and 12
aspheric surfaces. The focal length is 4.06 mm at f/1.89, with a half field of 39.8 degrees.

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
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.367 | air | stop |
| 2 | 1.592 | 0.605 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.629 | 0.059 | air | asphere |
| 4 | 10.098 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.377 | 0.336 | air | asphere |
| 6 | 8.537 | 0.265 | 1.544 / 55.9 | element 3, asphere |
| 7 | 11.446 | 0.19 | air | asphere |
| 8 | 6.931 | 0.33 | 1.639 / 23.5 | element 4, asphere |
| 9 | 4.032 | 0.266 | air | asphere |
| 10 | -25.689 | 0.841 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.115 | 0.312 | air | asphere |
| 12 | -4.059 | 0.4 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.49 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.662061 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1795 | 2.1298E-02 | 7.7177E-02 | -1.6295E-01 | 1.7349E-01 | -9.0071E-02 | 7.6662E-03 | 0 |
| 3 | -89.989 | -6.9842E-02 | 5.3215E-02 | 1.7503E-02 | -8.7151E-02 | 5.4939E-02 | -1.5081E-02 | 0 |
| 4 | -75.442 | -1.0219E-01 | 2.115E-01 | -1.5382E-01 | 5.7102E-02 | 2.1322E-02 | -1.4843E-02 | 0 |
| 5 | -4.1022 | -1.1451E-02 | 1.1799E-01 | 1.3266E-02 | -1.8583E-01 | 2.7648E-01 | -1.0075E-01 | 0 |
| 6 | -47.206 | -3.0841E-02 | -2.4006E-01 | 5.5023E-01 | -9.1365E-01 | 7.5321E-01 | -2.0675E-01 | 0 |
| 7 | -90 | -9.2301E-02 | -2.2449E-02 | 9.841E-02 | -3.5363E-01 | 4.4435E-01 | -2.0262E-01 | 3.0196E-02 |
| 8 | -1 | -2.7717E-01 | 3.8715E-01 | -5.5802E-01 | 4.8133E-01 | -1.8717E-01 | 1.9752E-02 | 1.8695E-03 |
| 9 | -27.947 | -2.3007E-01 | 3.2435E-01 | -4.2197E-01 | 3.5584E-01 | -1.6503E-01 | 3.8612E-02 | -3.6026E-03 |
| 10 | -9.7365 | -1.1707E-01 | 9.0921E-02 | -1.1243E-01 | 8.0011E-02 | -2.6434E-02 | 4.0061E-03 | -2.2716E-04 |
| 11 | -3.9399 | -9.4597E-02 | 6.2733E-02 | -5.003E-02 | 2.6594E-02 | -6.2988E-03 | 6.0335E-04 | -1.6218E-05 |
| 12 | -36.213 | -9.5534E-02 | 2.8327E-02 | -3.5414E-03 | 5.2867E-04 | -1.1796E-04 | 1.4254E-05 | -6.2513E-07 |
| 13 | -8.7875 | -6.2164E-02 | 2.2504E-02 | -6.6427E-03 | 1.2779E-03 | -1.4986E-04 | 9.5108E-06 | -2.4454E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.06 | mm | 0.0162 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.05 | mm | 0.0644 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 59.8 | mm | 0.478 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.78 | mm | 0.126 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.12 | mm | 0.017 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.99 | mm | 0.0159 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
