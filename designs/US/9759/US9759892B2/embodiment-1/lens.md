# Wide-angle lens, 5 elements, 3.68 mm, f/2.23

- lens: US9759892B2/embodiment-1
- source: US9759892B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 2.23
- half_field_deg: 56.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 6 aspheric surfaces. The
focal length is 3.68 mm at f/2.23, with a half field of 56.4 degrees.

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
- Half field: 56.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.649 | 1.102 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.497 | 1.887 | air | asphere |
| 3 | -22.763 | 3.2 | 1.633 / 23.4 | element 2, asphere |
| 4 | -26.941 | 0.244 | air | asphere |
| 5 | -48.942 | 2.492 | 1.544 / 55.9 | element 3, asphere |
| 6 | -3.478 | -0.519 | air | asphere |
| 7 | infinity | 3.828 | air | stop |
| 8 | 5.998 | 2.231 | 1.62 / 60.3 | element 4 |
| 9 | -4.503 | 0.07 | air |  |
| 10 | -4.311 | 0.5 | 1.847 / 23.8 | element 5 |
| 11 | -34.753 | 1 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 0.5 | 1.517 / 64.2 |  |
| 15 | infinity | 1.887 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | -1.775E-03 | 1.5774E-04 | -4.8791E-06 | 8.1925E-08 | -1.8707E-11 |
| 2 | -0.089345 | -1.6441E-03 | -3.3837E-04 | 2.6744E-05 | -7.5172E-06 | -4.1527E-20 |
| 3 | -23.631 | 8.92E-04 | -7.9833E-04 | 1.5105E-05 | -1.1539E-05 | 0 |
| 4 | -99 | 2.1134E-02 | -1.6245E-03 | -5.1946E-04 | 1.4455E-04 | 0 |
| 5 | 84.772 | 1.9684E-02 | -3.2573E-03 | -8.6478E-05 | 7.268E-05 | 0 |
| 6 | 0.20672 | 9.8747E-04 | -1.0951E-04 | 8.537E-06 | -5.2382E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.23 | mm | 0.0418 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -329.93 | mm | 2.64 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.75 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.51 | mm | 0.0361 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.86 | mm | 0.0469 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
