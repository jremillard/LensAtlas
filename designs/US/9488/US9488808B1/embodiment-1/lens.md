# Miniature camera lens, 6 elements, 6.44 mm, f/3

- lens: US9488808B1/embodiment-1
- source: US9488808B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.44
- f_number: 3
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.44 mm at f/3, with a half field of 23 degrees.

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
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.679 | 0.753 | 1.544 / 55.9 | element 1, asphere |
| 2 | -59.361 | 0.012 | air | asphere |
| 3 | infinity | 0.043 | air | stop |
| 4 | 60.1 | 0.286 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.84 | 0.263 | air | asphere |
| 6 | 11.846 | 0.479 | 1.639 / 23.5 | element 3, asphere |
| 7 | 10.138 | 0.134 | air | asphere |
| 8 | 23.471 | 0.388 | 1.544 / 55.9 | element 4, asphere |
| 9 | 3.939 | 0.352 | air | asphere |
| 10 | 6.639 | 0.406 | 1.639 / 23.5 | element 5, asphere |
| 11 | 15.355 | 1.559 | air | asphere |
| 12 | -2.708 | 0.488 | 1.544 / 55.9 | element 6, asphere |
| 13 | -6.493 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.9905 | 1.4747E-01 | -9.0801E-02 | 6.4144E-02 | -3.2126E-02 | 5.2415E-03 | -4.9261E-04 | 0 |
| 2 | -90 | -1.1657E-01 | 3.4557E-01 | -5.1313E-01 | 4.032E-01 | -1.6726E-01 | 2.8815E-02 | 0 |
| 4 | 23.396 | -1.5617E-01 | 5.3312E-01 | -7.6102E-01 | 6.147E-01 | -2.5561E-01 | 4.2637E-02 | 0 |
| 5 | 7.863 | -1.2885E-01 | 3.5786E-01 | -3.7793E-01 | 2.3337E-01 | 1.0249E-01 | -1.3265E-01 | 0 |
| 6 | -24.799 | -1.2991E-01 | 2.0201E-01 | -1.9648E-02 | 1.4381E-02 | -1.204E-03 | -2.1851E-02 | 0 |
| 7 | 86.927 | -1.8543E-01 | 3.2571E-01 | -1.5259E-01 | -6.2244E-02 | 2.3679E-01 | -1.3582E-01 | 0 |
| 8 | 84.052 | -2.0076E-01 | 4.815E-01 | -5.57E-01 | 2.788E-01 | 3.5831E-02 | -5.0224E-02 | 0 |
| 9 | -7.9854 | -1.171E-01 | 4.0987E-01 | -5.5591E-01 | 4.03E-01 | -1.5234E-01 | 2.5138E-02 | 0 |
| 10 | -5.2127 | -1.6121E-01 | 1.7628E-01 | -9.5116E-02 | 2.6181E-02 | -3.1053E-03 | -3.5228E-04 | 0 |
| 11 | 28.673 | -9.8368E-02 | 9.382E-02 | -5.6034E-02 | 3.3588E-02 | -1.5119E-02 | 3.528E-03 | -3.3686E-04 |
| 12 | 0.16311 | -1.0454E-01 | 1.0696E-01 | -6.121E-02 | 1.9174E-02 | -2.9574E-03 | 1.9326E-04 | -2.4189E-06 |
| 13 | -15.781 | -1.2563E-01 | 9.071E-02 | -4.051E-02 | 9.7461E-03 | -1.1985E-03 | 4.734E-05 | 2.2159E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.44 | mm | 0.0258 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.43 | mm | 0.0514 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -123.59 | mm | 0.989 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.76 | mm | 0.0701 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.98 | mm | 0.144 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.94 | mm | 0.0715 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
