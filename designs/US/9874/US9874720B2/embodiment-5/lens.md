# Miniature camera lens, 5 elements, 4.19 mm, f/2.02

- lens: US9874720B2/embodiment-5
- source: US9874720B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.19
- f_number: 2.02
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.19 mm at f/2.02, with a half field of 37.5 degrees.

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
| 1 | infinity | -0.409 | air | stop |
| 2 | 1.422 | 0.628 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.785 | 0.042 | air | asphere |
| 4 | 65.061 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.932 | 0.347 | air | asphere |
| 6 | -19.301 | 0.402 | 1.639 / 23.5 | element 3, asphere |
| 7 | -19.735 | 0.474 | air | asphere |
| 8 | 3.2 | 0.301 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.717 | 0.434 | air | asphere |
| 10 | 2.082 | 0.713 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.556 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.459 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.341 | 1.7063E-01 | -1.6929E-03 | -1.7319E-01 | 2.6395E-01 | -1.3905E-01 | 0 | 0 |
| 3 | 89.901 | -2.0149E-01 | 3.8437E-01 | -3.2421E-01 | 9.8898E-02 | -1.7931E-02 | 0 | 0 |
| 4 | -20.38 | -2.2908E-01 | 6.3941E-01 | -6.774E-01 | 3.7293E-01 | -6.592E-02 | 0 | 0 |
| 5 | -32.967 | -6.5327E-03 | 2.7135E-01 | -2.2748E-01 | -3.1428E-02 | 2.142E-01 | 0 | 0 |
| 6 | 34.515 | -1.5939E-01 | 6.4187E-02 | -1.8357E-01 | 4.5398E-01 | -5.2698E-01 | 2.9575E-01 | 0 |
| 7 | 53.708 | -1.4997E-01 | 1.0273E-01 | -2.0582E-01 | 3.6118E-01 | -3.0273E-01 | 1.2149E-01 | 0 |
| 8 | -90 | 3.1097E-02 | -1.7291E-01 | 9.7627E-02 | -2.8834E-02 | -1.4635E-02 | 8.2738E-03 | 0 |
| 9 | -89.881 | 6.1132E-04 | -7.3771E-02 | 4.5126E-02 | -2.2341E-02 | 7.3166E-03 | -8.2201E-04 | -4.7331E-05 |
| 10 | -24.765 | -1.5404E-01 | 3.4391E-02 | 5.9047E-03 | -3.2867E-03 | 4.5032E-04 | -1.7484E-05 | -4.5361E-07 |
| 11 | -7.6073 | -9.8884E-02 | 4.2029E-02 | -1.7838E-02 | 5.2802E-03 | -9.5575E-04 | 9.3717E-05 | -3.7484E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.0168 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.56 | mm | 0.0525 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2152.23 | mm | 17.2 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -37.23 | mm | 0.298 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -21.81 | mm | 0.174 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
