# Camera lens, 5 elements, 10.74 mm, f/2.85

- lens: US10802251B2/embodiment-14
- source: US10802251B2
- example: Embodiment 14, TABLE-US-00039 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.74
- f_number: 2.85
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 10.74 mm at f/2.85, with a half field of 15.1 degrees.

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
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.3 | 2 / 25.5 |  |
| 2 | infinity | 1.253 | air |  |
| 3 | infinity | -0.423 | air | stop |
| 4 | 3.712 | 1.948 | 1.545 / 56 | element 1, asphere |
| 5 | -3.771 | 0.089 | air | asphere |
| 6 | -2.498 | 1.763 | 1.584 / 28.2 | element 2, asphere |
| 7 | 10.961 | 0.05 | air | asphere |
| 8 | 3.428 | 1.22 | 1.66 / 20.4 | element 3, asphere |
| 9 | 4.174 | 0.294 | air | asphere |
| 10 | infinity | 0.056 | air |  |
| 11 | 6.576 | 0.381 | 1.66 / 20.4 | element 4, asphere |
| 12 | 166.731 | 0.529 | air | asphere |
| 13 | -10.869 | 0.37 | 1.639 / 23.3 | element 5, asphere |
| 14 | 13.031 | 1.5 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 2.713 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.042907 | -2.9374E-03 | -1.0943E-03 | 5.4994E-04 | -3.1288E-04 | 7.0967E-05 | -7.0316E-06 | 0 |
| 5 | -1.4484 | 2.1642E-02 | -8.246E-03 | 3.171E-03 | -1.0604E-03 | 1.602E-04 | -9.1423E-06 | 0 |
| 6 | -1.5623 | 5.3617E-02 | -2.1278E-02 | 8.121E-03 | -2.2024E-03 | 3.1675E-04 | -1.958E-05 | 0 |
| 7 | 35.457 | 5.9338E-02 | -5.8496E-02 | 2.4612E-02 | -3.9447E-03 | -3.4415E-04 | 1.2091E-04 | 0 |
| 8 | -0.56789 | 1.3054E-02 | -3.5524E-02 | 1.3506E-02 | -3.2156E-04 | -1.0088E-03 | 2.0002E-04 | 0 |
| 9 | -0.11548 | -8.2356E-02 | 3.8729E-02 | -1.7347E-02 | 3.6542E-03 | -4.1451E-04 | 1.1915E-04 | 0 |
| 11 | 4.1157 | -1.0484E-01 | 4.4012E-02 | 2.6824E-02 | -1.8925E-02 | -9.4697E-03 | 8.4772E-03 | -1.5065E-03 |
| 12 | 50 | -6.3501E-02 | 4.6716E-02 | 9.2003E-03 | 9.5917E-03 | -2.8973E-02 | 1.4675E-02 | -2.2653E-03 |
| 13 | -12.505 | -1.0362E-01 | 4.2869E-02 | -4.6013E-03 | 5.337E-04 | -6.3604E-03 | 3.6312E-03 | -5.647E-04 |
| 14 | 49.872 | -8.3831E-02 | 3.232E-02 | -7.6157E-03 | -1.9718E-03 | 1.33E-03 | -1.8575E-04 | -2.3841E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.74 | mm | 0.043 | printed | TABLE-US-00039 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.78 | mm | 0.0302 | printed | TABLE-US-00039 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.32 | mm | 0.0266 | printed | TABLE-US-00039 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.6 | mm | 0.141 | printed | TABLE-US-00039 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.36 | mm | 0.0829 | printed | TABLE-US-00039 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.22 | mm | 0.0738 | printed | TABLE-US-00039 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
