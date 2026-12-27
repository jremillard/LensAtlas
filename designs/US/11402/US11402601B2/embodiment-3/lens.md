# Miniature camera lens, 7 elements, 3.9 mm, f/1.85

- lens: US11402601B2/embodiment-3
- source: US11402601B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 1.85
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Plastic lens assembly,
imaging lens module and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 3.9 mm at f/1.85, with a half field of 44.9 degrees.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.87 | 0.395 | 1.545 / 56.1 | element 1, asphere |
| 2 | 2.917 | 0.157 | air | asphere |
| 3 | infinity | 0.364 | air | stop |
| 4 | 8.31 | 0.501 | 1.544 / 56 | element 2, asphere |
| 5 | -4.111 | 0.036 | air | asphere |
| 6 | -11.953 | 0.23 | 1.669 / 19.5 | element 3, asphere |
| 7 | 9.527 | 0.176 | air | asphere |
| 8 | -14.001 | 0.259 | 1.614 / 26 | element 4, asphere |
| 9 | 17.107 | 0.148 | air | asphere |
| 10 | -4.745 | 0.715 | 1.566 / 37.4 | element 5, asphere |
| 11 | -1.034 | 0.05 | air | asphere |
| 12 | -33.778 | 0.35 | 1.669 / 19.5 | element 6, asphere |
| 13 | 4.453 | 0.323 | air | asphere |
| 14 | 1.548 | 0.38 | 1.614 / 26 | element 7, asphere |
| 15 | 0.888 | 0.5 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.695 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.63418 | -7.6189E-03 | 1.0132E-01 | -1.803E-01 | 1.4707E-01 | -5.489E-02 | 0 | 0 |
| 2 | -3.4237 | 2.5469E-02 | -9.7951E-03 | -3.1281E-02 | -7.5113E-03 | 0 | 0 | 0 |
| 4 | -50.668 | -8.6188E-03 | -1.3633E-01 | 1.1528E-01 | -1.4368E-01 | 0 | 0 | 0 |
| 5 | -31.188 | 7.223E-03 | -8.7498E-01 | 1.9295E+00 | -1.8815E+00 | 6.417E-01 | 0 | 0 |
| 6 | -23.409 | 9.2689E-02 | -1.2826E+00 | 2.6985E+00 | -2.3399E+00 | 7.0633E-01 | 0 | 0 |
| 7 | -99 | 5.7203E-02 | -3.7118E-01 | 2.7501E-01 | 1.298E-02 | -1.4344E-01 | 5.3868E-02 | 0 |
| 8 | 76.259 | -8.3072E-02 | 3.9448E-01 | -7.3201E-01 | -3.4414E-01 | 8.9906E-01 | -3.1315E-01 | 0 |
| 9 | 99 | -3.4448E-01 | 1.0686E+00 | -1.67E+00 | 1.1691E+00 | -3.6931E-01 | 4.2129E-02 | 0 |
| 10 | 1.8113 | -4.2034E-01 | 1.167E+00 | -1.6283E+00 | 1.3193E+00 | -6.1799E-01 | 1.5286E-01 | -1.5276E-02 |
| 11 | -1.5471 | 1.5306E-01 | -1.6892E-01 | 1.3803E-01 | -2.9879E-01 | 3.9985E-01 | -2.5576E-01 | 8.2627E-02 |
| 12 | -81.988 | 3.7926E-01 | -3.4175E-01 | 1.1931E-01 | -2.7492E-02 | 2.4759E-02 | -2.0659E-02 | 7.9848E-03 |
| 13 | -58.189 | 2.247E-01 | -8.8248E-02 | -1.6631E-01 | 2.0415E-01 | -1.1091E-01 | 3.4317E-02 | -6.1572E-03 |
| 14 | -2.2259 | -2.4979E-01 | 4.2645E-02 | 3.5805E-02 | -2.8988E-02 | 1.0798E-02 | -2.3387E-03 | 2.9595E-04 |
| 15 | -3.8165 | -1.399E-01 | 1.3821E-02 | 2.5087E-02 | -1.2661E-02 | 2.8643E-03 | -3.6337E-04 | 2.6497E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -1.2945E-02 | 7.7865E-04 |
| 12 | -1.4435E-03 | 1.0015E-04 |
| 13 | 5.9485E-04 | -2.3936E-05 |
| 14 | -2.0213E-05 | 5.7473E-07 |
| 15 | -1.029E-06 | 1.624E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.43 | mm | 0.0674 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.13 | mm | 0.041 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.89 | mm | 0.0631 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.51 | mm | 0.1 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.86 | mm | 0.0469 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.34 | mm | 0.0347 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.9 deg | -2.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
