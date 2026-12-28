# Miniature camera lens, 7 elements, 4.29 mm, f/2.1

- lens: US10502931B2/embodiment-12
- source: US10502931B2
- example: Embodiment 12, TABLE-US-00044 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.29
- f_number: 2.1
- half_field_deg: 32.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image picking-up system,
image capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 4.29 mm at f/2.1, with a half field of 32.8 degrees.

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
- Half field: 32.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.342 | 0.19 | 1.535 / 56.3 | element 1, asphere |
| 2 | 5.485 | 0.1 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 3.052 | 0.344 | 1.53 / 55.8 | element 2, asphere |
| 5 | 2.727 | 0.139 | air | asphere |
| 6 | 1.735 | 0.811 | 1.544 / 55.9 | element 3, asphere |
| 7 | 112.278 | 0.083 | air | asphere |
| 8 | 8.158 | 0.276 | 1.544 / 55.9 | element 4, asphere |
| 9 | 16.325 | 0.227 | air | asphere |
| 10 | -7.275 | 0.506 | 1.671 / 19.5 | element 5, asphere |
| 11 | 12.517 | 0.601 | air | asphere |
| 12 | 4.571 | 1.116 | 1.544 / 55.9 | element 6, asphere |
| 13 | 16.143 | 0.198 | air | asphere |
| 14 | 2.315 | 0.829 | 1.639 / 23.2 | element 7, asphere |
| 15 | 1.435 | 0.5 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -34.934 | -3.5225E-02 | 2.5192E-02 | -1.055E-02 | 2.5958E-03 | -2.5159E-04 | 0 | 0 |
| 2 | -42.37 | -2.4863E-03 | 1.158E-03 | 9.4716E-03 | -3.6718E-03 | 0 | 0 | 0 |
| 4 | 0.73528 | -6.7385E-03 | -2.9192E-02 | 2.9023E-02 | -9.9154E-03 | 0 | 0 | 0 |
| 5 | -0.69568 | -9.7509E-02 | 1.343E-02 | 1.6472E-02 | -8.6493E-03 | 0 | 0 | 0 |
| 6 | -4.0053 | -4.6751E-03 | -1.1234E-02 | 1.776E-02 | -5.5933E-03 | 0 | 0 | 0 |
| 7 | -89.604 | -8.1861E-02 | 2.7206E-02 | 2.0732E-02 | -1.3178E-02 | 1.6431E-03 | 0 | 0 |
| 8 | -41.192 | -1.0654E-01 | 1.0782E-01 | -3.1327E-02 | -1.3996E-02 | 1.1117E-02 | -1.9637E-03 | 0 |
| 9 | -2.5791 | -1.3116E-01 | 1.7944E-01 | -1.0737E-01 | 2.6796E-02 | -1.828E-03 | 0 | 0 |
| 10 | -89.741 | -2.0164E-01 | 2.0193E-01 | -6.5789E-02 | -4.9917E-04 | 2.8007E-03 | 0 | 0 |
| 11 | -18.593 | -9.3846E-02 | 8.6202E-02 | -2.3093E-02 | 8.1282E-03 | -4.6316E-03 | 9.7846E-04 | 0 |
| 12 | 4.6105 | 1.6488E-02 | -5.1973E-02 | 3.1272E-02 | -1.1827E-02 | 2.2093E-03 | -6.0635E-05 | -3.5267E-05 |
| 13 | -5.3713 | 6.6033E-02 | -3.8992E-02 | 1.2473E-02 | -2.975E-03 | 5.1948E-04 | -5.7128E-05 | 2.5156E-06 |
| 14 | -9.9286 | -1.2394E-02 | -1.8225E-02 | 1.6521E-02 | -7.4591E-03 | 1.8078E-03 | -2.2392E-04 | 1.0955E-05 |
| 15 | -4.7064 | -3.9236E-02 | 1.254E-02 | -3.1722E-03 | 5.2704E-04 | -5.8765E-05 | 3.7041E-06 | -9.4344E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.29 | mm | 0.0172 | printed | TABLE-US-00044 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20.1 | mm | 0.161 | printed | TABLE-US-00044 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -76.25 | mm | 0.61 | printed | TABLE-US-00044 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.23 | mm | 0.0258 | printed | TABLE-US-00044 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 29.62 | mm | 0.237 | printed | TABLE-US-00044 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.79 | mm | 0.0543 | printed | TABLE-US-00044 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.33 | mm | 0.0906 | printed | TABLE-US-00044 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -9.33 | mm | 0.0746 | printed | TABLE-US-00044 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
