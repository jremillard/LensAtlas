# Miniature camera lens, 6 elements, 3.42 mm, f/2.4

- lens: US9335519B2/embodiment-7
- source: US9335519B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 2.4
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.42 mm at
f/2.4, with a half field of 44 degrees.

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
- Half field: 44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.23432 | 0.513199 | 1.583 / 30.2 | element 1, asphere |
| 2 | 3.50342 | 0.110201 | air | asphere |
| 3 | infinity | 0.044887 | air | stop |
| 4 | 23.50347 | 0.551374 | 1.53 / 55.8 | element 2, asphere |
| 5 | -5.63405 | 0.213386 | air | asphere |
| 6 | -3.58109 | 0.366481 | 1.64 / 23.3 | element 3, asphere |
| 7 | -23.3688 | 0.087352 | air | asphere |
| 8 | -6.16082 | 1.196161 | 1.565 / 58 | element 4, asphere |
| 9 | -3.33977 | 0.366372 | air | asphere |
| 10 | -11.5528 | 0.781785 | 1.565 / 58 | element 5, asphere |
| 11 | -1.04073 | 0.05 | air | asphere |
| 12 | 6.05551 | 0.742771 | 1.565 / 54.5 | element 6, asphere |
| 13 | 0.92116 | 0.8 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.395191 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 2.49131 | 8.59106E-03 | 1.20367E-02 | -1.25382E-02 | 8.67534E-03 | 0 | 0 |
| 2 | -10.345704 | 1.04091E-01 | 7.74499E-02 | -1.85107E-01 | 3.92295E-01 | 0 | 0 |
| 4 | 33.098625 | 3.70761E-03 | 1.73344E-02 | -1.08809E-01 | 1.99307E-01 | 0 | 0 |
| 5 | -12.410541 | -1.16308E-01 | -6.68013E-02 | -5.54356E-02 | -4.76882E-02 | 0 | 0 |
| 6 | -1.131371 | -1.67518E-01 | -8.2304E-02 | -2.80179E-02 | -1.42312E-01 | 0 | 0 |
| 7 | 50 | -9.07454E-03 | -1.54396E-02 | 9.76584E-03 | -7.24296E-03 | 0 | 0 |
| 8 | -50 | 2.43294E-03 | -1.53774E-02 | 1.26876E-02 | -7.89194E-03 | 0 | 0 |
| 9 | -11.057917 | -7.81428E-02 | -9.16372E-04 | -1.32116E-03 | -1.98095E-05 | 0 | 0 |
| 10 | 31.798924 | -3.77048E-02 | 1.96088E-03 | 6.18678E-04 | 1.71311E-04 | 8.79729E-05 | -2.37936E-05 |
| 11 | -3.311421 | -4.28082E-02 | 8.5897E-03 | 5.7944E-04 | 3.72054E-05 | 7.67068E-07 | -4.82594E-06 |
| 12 | -50 | -1.61625E-02 | -3.31467E-03 | 1.31466E-03 | -1.47245E-04 | 2.9286E-06 | 2.96632E-07 |
| 13 | -4.057565 | -1.92853E-02 | 1.1962E-03 | 1.57163E-04 | -5.87689E-05 | 5.87104E-06 | -2.20312E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4197 | mm | 0.0137 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.2083 | mm | 0.0737 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.6314 | mm | 0.0691 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.6562 | mm | 0.0532 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.1953 | mm | 0.0896 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.9714 | mm | 0.0158 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.0288 | mm | 0.0162 | printed | TABLE-US-00018 or the text next to it |
| ih | image height of the chief ray, magnitude | 44 deg | 3.3023 | mm | 0.066 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 8, 9, 10,
  11, 12, 13 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
