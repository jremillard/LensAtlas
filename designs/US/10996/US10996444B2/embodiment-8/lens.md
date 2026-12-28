# Wide-angle lens, 7 elements, 0.86 mm, f/1.68

- lens: US10996444B2/embodiment-8
- source: US10996444B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.86
- f_number: 1.68
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 0.86 mm at f/1.68, with a half field of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.866 | 2.812 | 1.729 / 54.5 | element 1, asphere |
| 2 | 3.243 | 3.226 | air | asphere |
| 3 | 18.358 | 0.8 | 1.62 / 60.3 | element 2, asphere |
| 4 | 2.572 | 3.388 | air | asphere |
| 5 | -8.089 | 2.604 | 1.847 / 23.8 | element 3, asphere |
| 6 | -4.979 | 2.223 | air | asphere |
| 7 | infinity | 0.242 | air | stop |
| 8 | 6.444 | 1.09 | 1.754 / 52.3 | element 4, asphere |
| 9 | -9.133 | 0.16 | air | asphere |
| 10 | 15.48 | 2.156 | 1.62 / 60.3 | element 5, asphere |
| 11 | -1.273 | 0.01 | 1.514 / 38.8 | asphere |
| 12 | -1.78 | 0.6 | 1.847 / 23.8 | element 6, asphere |
| 13 | 10.558 | 0.255 | air | asphere |
| 14 | 3.972 | 2.087 | 1.62 / 60.3 | element 7, asphere |
| 15 | -2.756 | 0.5 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.54368 | -1.6479E-04 | 6.146E-07 | -1.2605E-10 | 0 | 0 |
| 2 | -0.79231 | -5.5163E-03 | 1.0066E-04 | -1.1981E-06 | 1.895E-09 | 0 |
| 3 | 3.9338 | 3.2578E-04 | -5.9296E-06 | 2.0501E-07 | -6.7748E-10 | 0 |
| 4 | -0.8024 | 1.2054E-02 | 2.3085E-04 | 1.2621E-05 | 5.4905E-07 | 0 |
| 5 | 4.8345 | -2.499E-03 | -2.8682E-05 | 3.0112E-05 | 0 | 0 |
| 6 | -1.9522 | -5.3885E-04 | 4.6533E-06 | 7.7893E-06 | 0 | 0 |
| 8 | 3.7867 | 2.9325E-03 | 1.7996E-04 | -1.8793E-04 | 0 | 0 |
| 9 | -22.538 | 4.1167E-04 | 1.5688E-03 | -4.7173E-04 | 0 | 0 |
| 10 | 69.432 | 1.1392E-03 | 1.6026E-03 | -1.923E-04 | 0 | 0 |
| 11 | -2.0155 | -1.66E-02 | -2.0068E-02 | 8.9476E-04 | 0 | 0 |
| 12 | -0.2838 | -4.8647E-02 | 1.8265E-03 | -2.7716E-04 | 0 | 0 |
| 13 | -20 | -3.9261E-02 | 8.5766E-03 | -5.5124E-04 | 4.0701E-05 | 0 |
| 14 | -15.773 | -3.0605E-03 | -7.1276E-03 | 2.4394E-03 | -2.7732E-04 | 1.1074E-05 |
| 15 | -1.7601 | 2.6529E-02 | -8.9852E-03 | 1.503E-03 | -1.2342E-04 | 4.0567E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.86 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.03 | mm | 0.0482 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.92 | mm | 0.0394 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.05 | mm | 0.0884 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.17 | mm | 0.0414 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.99 | mm | 0.0159 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.76 | mm | 0.0141 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, aspheric terms, which surfaces belong to an element.
- Table 16 leaves cells blank without showing which. The A10 values are read as surfaces 2 to 4 and
  13 to 15 and the A12 values as surfaces 14 and 15; this assignment was chosen by ray trace.
