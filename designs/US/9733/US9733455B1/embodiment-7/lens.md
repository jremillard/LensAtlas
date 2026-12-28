# Wide-angle lens, 6 elements, 0.95 mm, f/2.03

- lens: US9733455B1/embodiment-7
- source: US9733455B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.95
- f_number: 2.03
- half_field_deg: 59.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 0.95 mm at f/2.03, with a half field of 59.8 degrees.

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
- Half field: 59.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.443 | 0.413 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.666 | 0.769 | air | asphere |
| 3 | 2.319 | 0.204 | 1.66 / 20.4 | element 2, asphere |
| 4 | -100 | 0.295 | air | asphere |
| 5 | infinity | -0.027 | air | stop |
| 6 | 2.523 | 0.413 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.154 | 0.05 | air | asphere |
| 8 | -3.918 | 0.3 | 1.66 / 20.4 | element 4, asphere |
| 9 | 1.912 | 0.07 | air | asphere |
| 10 | 3.474 | 0.852 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.537 | 0.207 | air | asphere |
| 12 | -1.596 | 0.3 | 1.66 / 20.4 | element 6, asphere |
| 13 | 4.452 | 0.3 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.245 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.2942 | 1.3761E-01 | -9.5727E-02 | 2.605E-02 | -2.0058E-03 | 0 | 0 | 0 |
| 2 | -0.60843 | 2.4635E-01 | 4.6703E-01 | -1.2966E+00 | 1.4574E+00 | -1.4342E+00 | 0 | 0 |
| 3 | -46.873 | 3.4403E-01 | -9.5824E-01 | 1.0891E+00 | -4.8086E+00 | 5.5399E+00 | 0 | 0 |
| 4 | -90 | 2.4164E-01 | -8.9252E-01 | 4.2605E+00 | -1.5673E+01 | 1.8666E+01 | 0 | 0 |
| 6 | -37.089 | 6.5319E-01 | 7.5292E-01 | -1.3565E+01 | 2.7959E+01 | -2.5845E+01 | 0 | 0 |
| 7 | -2.1189 | -6.1044E-01 | 3.4205E+00 | -2.2225E+01 | 2.5352E+01 | -4.8106E+01 | 0 | 0 |
| 8 | -90 | -1.7014E+00 | 5.5995E+00 | -3.161E+01 | 7.4829E+01 | -2.5368E+02 | 3.207E+02 | 0 |
| 9 | -16.342 | -7.6937E-01 | 2.3228E+00 | -7.9765E+00 | 2.1074E+01 | -3.1041E+01 | 1.8348E+01 | 0 |
| 10 | -36.042 | -2.5372E-01 | 4.5613E-01 | -1.0092E+00 | 3.9217E+00 | -5.8547E+00 | 2.6245E+00 | 0 |
| 11 | -2.0479 | 4.8649E-01 | -2.2941E+00 | 5.1226E+00 | -7.2712E+00 | 6.5641E+00 | -2.4767E+00 | 0 |
| 12 | -0.59773 | 1.3878E+00 | -4.9442E+00 | 9.7412E+00 | -1.3563E+01 | 1.1641E+01 | -5.1857E+00 | 9.0872E-01 |
| 13 | -58.693 | 2.4037E-01 | -7.5655E-01 | 8.0229E-01 | -6.1323E-01 | 2.9591E-01 | -6.8202E-02 | 4.8647E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.6 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.44 | mm | 0.0275 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.91 | mm | 0.0153 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 0.92 | mm | 0.00736 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.75 | mm | 0.014 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
