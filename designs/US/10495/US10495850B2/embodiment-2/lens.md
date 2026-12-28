# Miniature camera lens, 6 elements, 4.46 mm, f/2.8

- lens: US10495850B2/embodiment-2
- source: US10495850B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.46
- f_number: 2.8
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The
focal length is 4.46 mm at f/2.8, with a half field of 40.6 degrees.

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
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.302 | 0.6 | 1.804 / 46.5 | element 1 |
| 2 | 3.003 | 0.899 | air |  |
| 3 | 4.508 | 2.394 | 1.804 / 46.5 | element 2 |
| 4 | -14.529 | 0.138 | air |  |
| 5 | infinity | 0.106 | air | stop |
| 6 | 7.067 | 0.43 | 1.66 / 20.4 | element 3, asphere |
| 7 | 3.044 | 0.387 | air | asphere |
| 8 | 5.15 | 1.965 | 1.544 / 56 | element 4, asphere |
| 9 | -2.548 | 0.04 | air | asphere |
| 10 | 3.309 | 0.456 | 1.584 / 28.2 | element 5, asphere |
| 11 | 2.483 | 1.082 | air | asphere |
| 12 | 2.51 | 0.462 | 1.584 / 28.2 | element 6, asphere |
| 13 | 1.374 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 41.53 | -7.0869E-02 | 6.2889E-02 | -2.572E-01 | 5.3637E-01 | -5.5513E-01 | 2.1301E-01 | 0 |
| 7 | -2.8042 | -4.5496E-02 | 2.8957E-02 | -5.4734E-02 | 8.4714E-02 | -6.4204E-02 | 1.7563E-02 | 0 |
| 8 | -39.572 | 3.5405E-02 | -1.8067E-02 | 7.3103E-03 | -4.8275E-04 | -4.0109E-04 | 9.7436E-05 | -6.2922E-06 |
| 9 | -1.0739 | -1.5137E-02 | 3.0012E-02 | -3.4676E-02 | 2.1955E-02 | -8.0162E-03 | 1.5886E-03 | -1.2654E-04 |
| 10 | -19.862 | 2.589E-02 | -1.311E-02 | -2.1475E-03 | 1.986E-03 | -7.9384E-04 | 1.5108E-04 | -9.7326E-06 |
| 11 | -1.6725 | -2.6194E-02 | 2.0749E-02 | -1.2982E-02 | 3.9016E-03 | -6.1488E-04 | 4.957E-05 | -1.6171E-06 |
| 12 | -23.069 | -7.7868E-02 | 1.0657E-02 | 1.0907E-03 | -3.2962E-04 | 2.0204E-05 | 1.9218E-07 | -3.8682E-08 |
| 13 | -6.5311 | -4.2501E-02 | 8.0442E-03 | -9.374E-04 | 3.7997E-05 | 2.3619E-06 | -2.1076E-07 | 2.4072E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.46 | mm | 0.0178 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.76 | mm | 0.0621 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.53 | mm | 0.0362 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.46 | mm | 0.0677 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.44 | mm | 0.0275 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -21.39 | mm | 0.171 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.11 | mm | 0.0489 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
