# Miniature camera lens, 5 elements, 5.19 mm, f/2.84

- lens: US9606325B2/embodiment-7
- source: US9606325B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.19
- f_number: 2.84
- half_field_deg: 23.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.19 mm at f/2.84, with a half field of 23.6 degrees.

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
- Half field: 23.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.286 | air | stop |
| 2 | 1.571 | 0.794 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.905 | 0.06 | air | asphere |
| 4 | 5.577 | 0.326 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.704 | 0.394 | air | asphere |
| 6 | -3.04 | 0.277 | 1.64 / 23.3 | element 3, asphere |
| 7 | -4.551 | 0.729 | air | asphere |
| 8 | -7.804 | 0.76 | 1.583 / 30.2 | element 4, asphere |
| 9 | -2.722 | 0.569 | air | asphere |
| 10 | -79.167 | 0.314 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.706 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.284 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.29462 | 9.3719E-03 | 1.1123E-02 | -2.2619E-02 | 2.5424E-02 | -1.0176E-02 | 0 |
| 3 | 17.833 | 8.3209E-02 | -1.5755E-01 | 2.3013E-01 | -1.6511E-01 | 3.9827E-02 | 0 |
| 4 | -46.416 | 3.5535E-02 | -1.6121E-01 | 3.144E-01 | -2.3522E-01 | 4.294E-02 | 0 |
| 5 | -2.8097 | 4.671E-03 | 9.3318E-02 | -1.5627E-01 | 5.1091E-01 | -3.5228E-01 | 0 |
| 6 | 3.0641 | 9.6317E-02 | 6.512E-03 | 3.2855E-02 | 2.2029E-01 | -1.8834E-01 | 0 |
| 7 | 13.25 | 1.1259E-01 | 2.5994E-02 | 4.2778E-03 | 1.2697E-01 | -9.4198E-02 | 0 |
| 8 | 28.553 | -5.5951E-03 | -3.4893E-02 | 1.248E-02 | 1.6843E-03 | 2.9596E-04 | 0 |
| 9 | -3.8791 | -3.6569E-03 | -4.8911E-02 | 3.0045E-02 | -1.0053E-02 | 1.4852E-03 | 0 |
| 10 | -6.0235 | -1.4189E-01 | 2.76E-02 | 1.4647E-02 | -8.3871E-03 | 1.1787E-03 | 0 |
| 11 | -0.19433 | -1.9242E-01 | 7.815E-02 | -2.4367E-02 | 5.3013E-03 | -8.1399E-04 | 6.1615E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.19 | mm | 0.0208 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.97 | mm | 0.0318 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.41 | mm | 0.123 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.79 | mm | 0.0543 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
