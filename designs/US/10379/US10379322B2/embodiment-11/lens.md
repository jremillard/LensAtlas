# Miniature camera lens, 5 elements, 9.46 mm, f/2.7

- lens: US10379322B2/embodiment-11
- source: US10379322B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.46
- f_number: 2.7
- half_field_deg: 17.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9.46 mm at f/2.7, with a half field of 17.1 degrees.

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
- Half field: 17.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.2 | 1.517 / 64.2 |  |
| 2 | infinity | 0.8 | air |  |
| 3 | 2.716 | 1.108 | 1.545 / 56.1 | element 1, asphere |
| 4 | -142.857 | 0.016 | air | asphere |
| 5 | infinity | 0.168 | air | stop |
| 6 | -6.267 | 0.25 | 1.614 / 26 | element 2, asphere |
| 7 | 2.767 | 0.319 | air | asphere |
| 8 | 4.273 | 0.461 | 1.66 / 20.4 | element 3, asphere |
| 9 | -6.611 | 0.04 | air | asphere |
| 10 | -12.087 | 0.345 | 1.544 / 56 | element 4, asphere |
| 11 | -2.406 | 0.04 | air | asphere |
| 12 | 3.792 | 0.3 | 1.614 / 26 | element 5, asphere |
| 13 | 1.359 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 5.2 | 1.517 / 64.2 |  |
| 17 | infinity | 2.047 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.72181 | 5.8743E-04 | 4.7542E-03 | -3.7242E-03 | 1.1532E-03 | -1.9132E-04 | 0 | 0 |
| 4 | 90 | 5.8949E-03 | -9.4563E-04 | 2.2802E-03 | -1.5633E-03 | 1.9668E-04 | 0 | 0 |
| 6 | -99 | -1.1276E-01 | 1.3995E-01 | -8.1439E-02 | 2.6807E-02 | -4.7326E-03 | 3.4313E-04 | 0 |
| 7 | -9.5088 | -1.2682E-01 | 1.2675E-01 | -5.4422E-02 | 6.0501E-03 | 3.0098E-03 | -1.0884E-03 | 1.0186E-04 |
| 8 | -14.956 | -5.2127E-02 | 1.2139E-03 | 2.5899E-02 | -1.5984E-02 | 4.2871E-03 | -5.5731E-04 | 2.7584E-05 |
| 9 | -79.317 | 4.592E-02 | -1.2128E-01 | 1.2637E-01 | -6.7176E-02 | 2.0559E-02 | -3.4189E-03 | 2.4041E-04 |
| 10 | 53.912 | 6.8706E-02 | -1.4343E-01 | 1.4274E-01 | -6.7559E-02 | 1.715E-02 | -2.2941E-03 | 1.4563E-04 |
| 11 | -26.686 | 2.4998E-02 | -7.9188E-02 | 1.0654E-01 | -6.1405E-02 | 1.92E-02 | -3.2068E-03 | 2.3366E-04 |
| 12 | -2.7415 | 4.5745E-02 | -1.7727E-01 | 2.2409E-01 | -1.5446E-01 | 5.9089E-02 | -1.1684E-02 | 9.2082E-04 |
| 13 | -7.2067 | 6.2182E-02 | -1.3592E-01 | 1.4997E-01 | -1.0348E-01 | 4.2215E-02 | -9.2182E-03 | 8.2352E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.46 | mm | 0.0378 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.9 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.1 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.45 | mm | 0.0436 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.62 | mm | 0.029 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
