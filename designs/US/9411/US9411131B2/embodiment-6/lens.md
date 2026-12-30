# Miniature camera lens, 6 elements, 3.408 mm, f/2.4

- lens: US9411131B2/embodiment-6
- source: US9411131B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.408
- f_number: 2.4
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.408 mm at
f/2.4, with a half field of 35 degrees.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.029668 | air | stop |
| 2 | 2.8954 | 0.52156 | 1.565 / 58 | element 1, asphere |
| 3 | -7.24759 | 0.689145 | air | asphere |
| 4 | -1.48413 | 0.23 | 1.607 / 26.6 | element 2, asphere |
| 5 | -3.41132 | 0.239872 | air | asphere |
| 6 | 6.30964 | 0.965044 | 1.565 / 54.5 | element 3, asphere |
| 7 | -2.32431 | 0.05 | air | asphere |
| 8 | 19.2363 | 0.282111 | 1.64 / 23.3 | element 4, asphere |
| 9 | -5.58426 | 0.05 | air | asphere |
| 10 | 528.1766 | 0.3 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.82622 | 0.324626 | air | asphere |
| 12 | 1.19176 | 0.472858 | 1.583 / 30.2 | element 6, asphere |
| 13 | 0.9967 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.225151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -9.690012 | 1.05589E-02 | -5.72757E-02 | 1.84626E-02 | -7.73362E-02 | 0 | 0 |
| 3 | 36.32293 | -5.2212E-02 | -4.86417E-02 | 9.52386E-03 | -4.64593E-02 | 0 | 0 |
| 4 | -0.650766 | -5.0278E-02 | -2.62871E-02 | -1.47042E-02 | 1.17599E-02 | 0 | 0 |
| 5 | 5.727585 | -3.71271E-02 | 3.65516E-03 | 7.38554E-03 | 2.32848E-03 | 0 | 0 |
| 6 | -44.749031 | -1.30476E-02 | -5.12597E-03 | 2.06184E-03 | -1.35137E-03 | 0 | 0 |
| 7 | 0.228574 | 3.44159E-03 | -4.60924E-03 | -7.50965E-04 | -2.32002E-04 | 0 | 0 |
| 8 | 18.842408 | -4.20777E-02 | -7.37499E-03 | -2.16379E-03 | -6.58047E-04 | 0 | 0 |
| 9 | 9.116297 | 4.03037E-02 | -9.53185E-03 | 5.21507E-04 | 5.64967E-04 | 0 | 0 |
| 10 | -50 | -4.14358E-03 | -7.07317E-04 | 5.58814E-04 | -3.57723E-05 | -1.36856E-04 | -5.7592E-05 |
| 11 | -7.083912 | -3.5061E-02 | -5.62341E-03 | 1.62949E-03 | 5.756E-05 | -2.07819E-04 | 3.27006E-05 |
| 12 | -2.733238 | -1.35902E-01 | -3.38444E-03 | 3.81361E-03 | 1.07507E-03 | -1.30084E-04 | -2.22776E-05 |
| 13 | -2.183834 | -1.38907E-01 | 3.8416E-02 | -6.91706E-03 | -2.14617E-04 | 2.9423E-04 | -2.99856E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4081 | mm | 0.0136 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.731 | mm | 0.0298 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.532 | mm | 0.0363 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.133 | mm | 0.0251 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.792 | mm | 0.0543 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.144 | mm | 0.0252 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -97.429 | mm | 0.779 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 35 deg | 2.3927 | mm | 0.0479 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 9, 10 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 2.03944): the printed height is that without distortion.
