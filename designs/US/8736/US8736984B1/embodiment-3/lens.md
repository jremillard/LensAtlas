# Miniature camera lens, 5 elements, 2.3 mm, f/2.2

- lens: US8736984B1/embodiment-3
- source: US8736984B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.3
- f_number: 2.2
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.3 mm at f/2.2, with a
half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.137 | air | stop |
| 2 | 1.039 | 0.392 | 1.535 / 55.7 | element 1, asphere |
| 3 | 4.389 | 0.193 | air | asphere |
| 4 | 3.579 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.366 | 0.15 | air | asphere |
| 6 | 88.229 | 0.552 | 1.574 / 37.2 | element 3, asphere |
| 7 | -0.56 | 0.033 | air | asphere |
| 8 | -0.459 | 0.2 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.628 | 0.096 | air | asphere |
| 10 | 1.626 | 0.3 | 1.583 / 30.2 | element 5, asphere |
| 11 | 0.57 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.221 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.12141 | -2.722E-03 | 3.2053E-01 | -2.516E+00 | 9.2329E+00 | -1.5899E+01 | -1.4301E+00 | 0 |
| 3 | 49.993 | -2.6837E-01 | -2.8432E-01 | -7.6066E-01 | -1.2268E+00 | -8.8057E+00 | -4.2028E+00 | 0 |
| 4 | 36.063 | -1.0048E+00 | -9.7577E-01 | 1.5652E+00 | -1.1527E+01 | -6.3945E-01 | -3.1412E-01 | 0 |
| 5 | -9.6466 | -1.8407E-01 | -3.8202E-01 | -9.9083E-01 | 9.5252E+00 | -3.0331E+01 | 2.8245E+01 | 0 |
| 6 | 50 | 1.7927E-02 | -8.3856E-01 | 4.7984E+00 | -6.5062E+00 | -1.2641E+01 | 4.066E+01 | -3.5523E+01 |
| 7 | -2.8641 | 1.1773E-01 | -9.9172E-01 | 2.7677E+00 | -5.0681E+00 | 6.0736E+00 | -2.5627E+00 | 0 |
| 8 | -3.2474 | 6.6901E-01 | -1.1498E+00 | 4.5827E+00 | -1.8083E+01 | 3.6775E+01 | -3.9857E+01 | 1.7914E+01 |
| 9 | -5.3355 | -9.7207E-02 | 1.9872E+00 | -5.4583E+00 | 8.816E+00 | -8.2354E+00 | 3.819E+00 | -6.3077E-01 |
| 10 | -2.1787 | -1.5887E+00 | 3.8896E+00 | -7.85E+00 | 1.098E+01 | -8.9628E+00 | 3.8446E+00 | -6.7494E-01 |
| 11 | -5.3413 | -6.4899E-01 | 1.2388E+00 | -1.9676E+00 | 2.0619E+00 | -1.3318E+00 | 4.7638E-01 | -7.1422E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.44 | mm | 0.0195 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.61 | mm | 0.0289 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.97 | mm | 0.00776 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.91 | mm | 0.0393 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.68 | mm | 0.0134 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `f_element4` (calculated -4.95204): thin meniscus, 3-decimal radii are too
  coarse (table -4.95, printed -4.91).
