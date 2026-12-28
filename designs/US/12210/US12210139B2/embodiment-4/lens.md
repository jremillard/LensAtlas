# Wide-angle lens, 10 elements, 6.31 mm, f/1.64

- lens: US12210139B2/embodiment-4
- source: US12210139B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.31
- f_number: 1.64
- half_field_deg: 50.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system and
image capturing unit". It has 10 elements and 4 aspheric surfaces. The focal length is 6.31 mm at
f/1.64, with a half field of 50.2 degrees.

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
- Half field: 50.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250 | 0.84 | 1.806 / 40.7 | element 1, asphere |
| 2 | 7.543 | 1.65 | air | asphere |
| 3 | -57.1822 | 3.2 | 1.923 / 18.9 | element 2 |
| 4 | -13.368 | -0.22 | air |  |
| 5 | infinity | 0.65 | air | stop |
| 6 | -7.0921 | 2.03 | 1.603 / 38 | element 3 |
| 7 | 19.8955 | 0.005 | 1.514 / 38.8 | element 4 |
| 8 | 19.8955 | 3.28 | 1.618 / 63.4 | element 5 |
| 9 | -9.5238 | 0.1 | air |  |
| 10 | 18.4636 | 3.78 | 1.693 / 53.2 | element 6, asphere |
| 11 | -10.7511 | -1.61 | air | asphere |
| 12 | infinity | 1.71 | air |  |
| 13 | 18.4996 | 3.59 | 1.804 / 46.6 | element 7 |
| 14 | -13.0942 | 0.005 | 1.514 / 38.8 | element 8 |
| 15 | -13.0942 | 0.8 | 1.847 / 23.8 | element 9 |
| 16 | 8.1141 | 2.35 | air |  |
| 17 | 10.1221 | 4.96 | 1.623 / 58.2 | element 10 |
| 18 | 35.2344 | 1 | air |  |
| 19 | infinity | 0.9 | 1.517 / 64.2 |  |
| 20 | infinity | 0.992 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -27.5378 | 2.38049E-03 | -1.63344E-04 | 8.06003E-06 | -2.17012E-07 | 2.47156E-09 |
| 2 | -1.33248 | 3.85068E-03 | -1.09874E-04 | 3.29451E-06 | 3.95004E-07 | -3.96315E-09 |
| 10 | 3.23352 | -2.10264E-04 | 1.27798E-06 | -4.58634E-08 | 6.41195E-10 | 5.01217E-13 |
| 11 | 0.546766 | 1.74738E-04 | 8.84185E-07 | 5.11059E-08 | -1.49236E-09 | 2.57862E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.31 | mm | 0.0252 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.66 | mm | 0.0773 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 18.26 | mm | 0.146 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.43 | mm | 0.0674 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.89 | mm | 0.0871 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.35 | mm | 0.0828 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 10.05 | mm | 0.0804 | printed | TABLE-US-00009 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.82 | mm | 0.0466 | printed | TABLE-US-00009 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 21.19 | mm | 0.17 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
