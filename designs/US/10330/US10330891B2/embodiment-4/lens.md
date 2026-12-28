# Wide-angle lens, 6 elements, 2.54 mm, f/1.89

- lens: US10330891B2/embodiment-4
- source: US10330891B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.54
- f_number: 1.89
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.54 mm at f/1.89, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.571 | 0.443 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.684 | 0.072 | air | asphere |
| 3 | infinity | 0.105 | air | stop |
| 4 | -7.093 | 0.396 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.153 | 0.031 | air | asphere |
| 6 | -64.832 | 0.25 | 1.66 / 20.4 | element 3, asphere |
| 7 | 4.833 | 0.113 | air | asphere |
| 8 | 6.152 | 0.28 | 1.544 / 55.9 | element 4, asphere |
| 9 | 3.944 | 0.146 | air | asphere |
| 10 | -2.777 | 0.88 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.616 | 0.045 | air | asphere |
| 12 | 1.796 | 0.39 | 1.576 / 36.4 | element 6, asphere |
| 13 | 0.53 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.38806 | 3.1918E-03 | -3.477E-02 | 9.3345E-02 | -1.6165E-01 | 0 | 0 | 0 |
| 2 | -20.686 | 3.872E-02 | 1.5007E-02 | -5.1553E-01 | 4.4129E-01 | 0 | 0 | 0 |
| 4 | -11.894 | -7.3617E-02 | -1.4305E-01 | -1.4626E-01 | -2.0944E-01 | 0 | 0 | 0 |
| 5 | -3.8728 | -5.6101E-01 | 1.6339E+00 | -4.9427E+00 | 6.8277E+00 | -4.0008E+00 | 0 | 0 |
| 6 | -90 | -6.0897E-01 | 1.538E+00 | -4.925E+00 | 6.9683E+00 | -4.8707E+00 | 0 | 0 |
| 7 | -69.165 | -2.2355E-01 | 1.9106E-01 | -3.2132E-01 | 5.2298E-02 | 1.8367E-01 | -7.1001E-02 | 0 |
| 8 | -38.939 | -4.1874E-01 | 1.3896E-01 | -2.8309E-01 | 5.5587E-01 | -2.3905E-01 | 1.026E-02 | 0 |
| 9 | -24.429 | -2.3101E-01 | 1.3286E-01 | -2.192E-01 | 1.2656E-01 | -8.3785E-02 | 4.9684E-02 | 0 |
| 10 | -0.053677 | -6.5951E-03 | 2.4241E-02 | 1.5483E-01 | -6.2336E-01 | 6.3957E-01 | -2.3663E-01 | 2.4819E-02 |
| 11 | -1.6632 | 3.2129E-01 | -9.7452E-01 | 1.3826E+00 | -1.2815E+00 | 7.4642E-01 | -2.2554E-01 | 2.6122E-02 |
| 12 | -69.037 | 3.4875E-02 | -2.3076E-01 | 1.9065E-01 | -7.6828E-02 | 1.1276E-02 | 1.116E-03 | -3.3069E-04 |
| 13 | -4.8536 | -6.0023E-02 | -2.2081E-03 | 1.2101E-02 | -5.7736E-03 | 1.2473E-03 | -1.3333E-04 | 5.7747E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.54 | mm | 0.0102 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.69 | mm | 0.0375 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.53 | mm | 0.0442 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.81 | mm | 0.0545 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -21.15 | mm | 0.169 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.47 | mm | 0.0118 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
