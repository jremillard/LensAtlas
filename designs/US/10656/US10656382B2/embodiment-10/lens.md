# Wide-angle lens, 5 elements, 2.82 mm, f/2.1

- lens: US10656382B2/embodiment-10
- source: US10656382B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.82
- f_number: 2.1
- half_field_deg: 53.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.82 mm at f/2.1, with a half field of 53.4 degrees.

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
- Half field: 53.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.105 | 0.371 | 1.514 / 56.8 | element 1, asphere |
| 2 | 4.732 | 0.961 | air | asphere |
| 3 | infinity | -0.064 | air | stop |
| 4 | 3.686 | 1.259 | 1.544 / 56 | element 2, asphere |
| 5 | -1.52 | 0.03 | air | asphere |
| 6 | 2.635 | 0.25 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.382 | 0.529 | air | asphere |
| 8 | -4.734 | 1.469 | 1.544 / 56 | element 4, asphere |
| 9 | -1.039 | 0.06 | air | asphere |
| 10 | 2.805 | 0.571 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.932 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.661 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.7636E-01 | -1.1363E-01 | 6.3921E-02 | -2.4325E-02 | 4.8655E-03 | -3.9442E-04 | 0 |
| 2 | -20.928 | 2.7826E-01 | -1.4107E-01 | 1.0537E-01 | -2.603E-02 | -4.4142E-03 | 0 | 0 |
| 4 | 0.45068 | 5.9835E-03 | -3.8477E-02 | 4.4414E-02 | -6.0448E-02 | 0 | 0 | 0 |
| 5 | -5.0755 | -8.8476E-02 | 5.4768E-03 | -1.5283E-03 | -3.1948E-03 | -6.1503E-03 | 0 | 0 |
| 6 | -20.501 | -1.0625E-01 | 2.4549E-02 | -9.1951E-03 | -5.6352E-03 | -3.9355E-04 | 0 | 0 |
| 7 | -6.3779 | -5.7853E-02 | 4.5602E-02 | -2.7519E-02 | 9.174E-03 | -1.2908E-03 | 0 | 0 |
| 8 | -87.039 | -1.9317E-02 | 4.3063E-02 | -3.205E-02 | 1.4488E-02 | -3.3206E-03 | 2.6522E-04 | 0 |
| 9 | -2.3585 | 2.7674E-02 | -5.1939E-02 | 1.8852E-02 | 6.0939E-03 | -7.4859E-03 | 2.3498E-03 | -2.4506E-04 |
| 10 | -41.053 | -3.2548E-02 | -3.9789E-02 | 2.3636E-02 | -5.557E-03 | -4.1022E-04 | 3.6907E-04 | -3.8896E-05 |
| 11 | -5.1547 | -6.2361E-02 | 1.8414E-02 | -4.1885E-03 | 5.7681E-04 | -4.6431E-05 | 1.8024E-06 | -1.3664E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.82 | mm | 0.0113 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.41 | mm | 0.0513 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.93 | mm | 0.0394 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.15 | mm | 0.0172 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.48 | mm | 0.0198 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
