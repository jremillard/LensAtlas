# Zoom lens, 17 elements, 71.4 to 294 mm, f/4.05 to 5.7

- lens: US7158315B2/table-15
- source: US7158315B2
- example: Table 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.05 to 5.7
- half_field_deg: 11.29 to 2.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/4.05 to 5.7, with a half field of
11.29 to 2.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d30 |
|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.05 | 11.285 | 2 | 28.49089 | 48.78871 |
| 2 | 134.9 | 4.29 | 5.88 | 33.4826 | 17.7486 | 52.492753 |
| 3 | 294 | 5.7 | 2.72 | 46.17223 | 0.31866 | 81.790278 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 381.8649 | 3.2698 | 1.51633 / 64.14 | element 1 |
| 2 | -381.8649 | 14.63133 | air |  |
| 3 | 71.5714 | 2.5 | 1.761821 / 26.52 | element 2 |
| 4 | 49.9993 | 8.2004 | 1.496999 / 81.54 | element 3 |
| 5 | -1251.096 | d5 | air |  |
| 6 | -459.6483 | 1.4 | 1.772499 / 49.6 | element 4 |
| 7 | 73.4579 | 2.3256 | air |  |
| 8 | -148.2025 | 1.4 | 1.772499 / 49.6 | element 5 |
| 9 | 30.9506 | 4.0346 | 1.84666 / 23.78 | element 6 |
| 10 | 507.9596 | 2.1322 | air |  |
| 11 | -53.4502 | 1.4 | 1.772499 / 49.6 | element 7 |
| 12 | 745.1895 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 299.418 | 2.5704 | 1.740999 / 52.64 | element 8 |
| 15 | -74.3861 | 0.2 | air |  |
| 16 | 58.6516 | 5.0344 | 1.496999 / 81.54 | element 9 |
| 17 | -40.94 | 1.4 | 1.800999 / 34.97 | element 10 |
| 18 | -586.8839 | 0.2 | air |  |
| 19 | 32.9311 | 3.058 | 1.603112 / 60.64 | element 11 |
| 20 | 86.6358 | 8.702 | air |  |
| 21 | 66.7204 | 1.3 | 1.84666 / 23.78 | element 12 |
| 22 | 34.9761 | 4.3431 | 1.48749 / 70.23 | element 13 |
| 23 | -113.9382 | 5 | air |  |
| 24 | 249.3959 | 3.6484 | 1.805181 / 25.42 | element 14 |
| 25 | -36.8058 | 1.2 | 1.804398 / 39.58 | element 15 |
| 26 | 39.1458 | 10.9499 | air |  |
| 27 | 57.2414 | 2.6768 | 1.688931 / 31.07 | element 16 |
| 28 | -326.2393 | 3.9442 | air |  |
| 29 | -22.0804 | 1.2 | 1.772499 / 49.6 | element 17 |
| 30 | -37.9653 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
