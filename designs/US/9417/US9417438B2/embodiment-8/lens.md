# Wide-angle lens, 5 elements, 1.59 mm, f/2.2

- lens: US9417438B2/embodiment-8
- source: US9417438B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.59
- f_number: 2.2
- half_field_deg: 47.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.59 mm at f/2.2, with a half field of 47.8 degrees.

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
- Half field: 47.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.304 | 0.28 | 1.57 / 37 | element 1, asphere |
| 2 | 19.522 | 0.383 | air | asphere |
| 3 | infinity | 0.048 | air | stop |
| 4 | 22.568 | 0.337 | 1.544 / 55.9 | element 2, asphere |
| 5 | -10.563 | 0.039 | air | asphere |
| 6 | 2.177 | 0.2 | 1.633 / 23.4 | element 3, asphere |
| 7 | 1.65 | 0.063 | air | asphere |
| 8 | 97.912 | 0.857 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.516 | 0.03 | air | asphere |
| 10 | 0.835 | 0.25 | 1.633 / 23.4 | element 5, asphere |
| 11 | 0.391 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.422 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -75.559 | 3.8881E-01 | -2.0241E-01 | -1.454E-01 | 1.3344E+00 | -2.7084E+00 | 2.9313E+00 | -1.3856E+00 |
| 2 | -11.374 | 5.2532E-01 | 5.0834E-01 | -7.146E+00 | 2.8565E+01 | -5.2805E+01 | 4.2574E+01 | -1.1811E+01 |
| 4 | -90 | -7.3037E-02 | -3.0287E+00 | 1.8549E+01 | -8.9968E+01 | 0 | 0 | 0 |
| 5 | -90 | -2.0064E+00 | 8.7407E+00 | -5.3352E+01 | 1.6433E+02 | -2.2602E+02 | 0 | 0 |
| 6 | 6.6634 | -2.6238E+00 | 8.8377E+00 | -4.5345E+01 | 1.3105E+02 | -1.5898E+02 | 7.0505E+01 | 0 |
| 7 | -24.371 | -1.9032E-01 | -1.6586E+00 | 9.7925E+00 | -3.0907E+01 | 4.6718E+01 | -2.4655E+01 | 0 |
| 8 | -90 | 3.6189E-01 | -1.8631E+00 | 7.7586E+00 | -2.116E+01 | 2.9501E+01 | -1.5697E+01 | 0 |
| 9 | -1.9954 | 3.1306E-01 | -2.6823E+00 | 7.6673E+00 | -1.2743E+01 | 1.2421E+01 | -5.1096E+00 | 1.2446E-01 |
| 10 | -12.094 | 1.2517E-02 | -1.8563E+00 | 4.7948E+00 | -6.6308E+00 | 4.9182E+00 | -1.814E+00 | 2.5983E-01 |
| 11 | -3.7218 | -4.532E-01 | 4.0533E-01 | -2.2523E-01 | -3.6894E-03 | 7.1779E-02 | -3.3361E-02 | 4.9345E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.59 | mm | 0.00636 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -216.89 | mm | 1.74 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.27 | mm | 0.106 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.63 | mm | 0.101 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.95 | mm | 0.0076 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.49 | mm | 0.0119 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
