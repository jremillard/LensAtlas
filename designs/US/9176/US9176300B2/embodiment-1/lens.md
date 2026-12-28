# Wide-angle lens, 6 elements, 2 mm, f/2.4

- lens: US9176300B2/embodiment-1
- source: US9176300B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 2.4
- half_field_deg: 61.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
device and vehicle photographing device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2 mm at f/2.4, with a half field of 61.4 degrees.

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
- Half field: 61.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.206 | 0.5 | 1.535 / 56.3 | element 1, asphere |
| 2 | 1.634 | 3.065 | air | asphere |
| 3 | -4.758 | 2.419 | 1.544 / 55.9 | element 2, asphere |
| 4 | -5.185 | 0.22 | air | asphere |
| 5 | infinity | -0.17 | air | stop |
| 6 | 3.011 | 1.693 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.841 | 0.311 | air | asphere |
| 8 | -10.819 | 0.5 | 1.634 / 23.8 | element 4, asphere |
| 9 | 2.827 | 0.05 | air | asphere |
| 10 | 2.857 | 2 | 1.544 / 55.9 | element 5, asphere |
| 11 | -4.408 | 0.1 | air | asphere |
| 12 | 19.422 | 0.4 | 1.634 / 23.8 | element 6, asphere |
| 13 | 4.227 | 0.222 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -8.5054 | 1.2262E-03 | -7.4782E-06 | -2.2015E-06 | 1.2305E-07 | 0 | 0 |
| 2 | -0.93836 | 5.0482E-03 | 1.1988E-03 | 1.5813E-04 | -4.5758E-05 | 0 | 0 |
| 3 | 1.08 | -8.9748E-03 | 9.6202E-04 | 5.2464E-04 | -6.3632E-05 | 0 | 0 |
| 4 | -88.634 | -3.8627E-02 | 4.9735E-02 | -2.4176E-02 | 7.4432E-03 | 0 | 0 |
| 6 | 0.029764 | 1.6367E-02 | -2.3109E-02 | 1.9132E-02 | -9.309E-03 | 0 | 0 |
| 7 | 2.2389 | -5.0199E-02 | 2.1608E-02 | -2.7903E-03 | -3.571E-04 | 0 | 0 |
| 8 | 20 | -8.557E-02 | 4.9231E-03 | 5.1587E-03 | -4.7925E-03 | 0 | 0 |
| 9 | -7.0989 | -2.1095E-02 | 3.8109E-03 | 6.9525E-03 | -2.5276E-03 | 0 | 0 |
| 10 | -9.3761 | -8.8326E-03 | -1.4388E-03 | 7.8752E-03 | -2.1185E-03 | 0 | 0 |
| 11 | 1.4607 | -1.163E-01 | 6.3772E-02 | -1.9565E-02 | 2.5856E-03 | 0 | 0 |
| 12 | -34.705 | -1.9505E-01 | 7.4061E-02 | -1.5277E-02 | 5.5118E-04 | -8.6869E-06 | 5.4417E-05 |
| 13 | 0.61239 | -9.6897E-02 | 3.1665E-02 | -6.8889E-03 | 7.8804E-04 | -3.668E-05 | 5.8335E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.31 | mm | 0.0345 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 106.63 | mm | 0.853 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.49 | mm | 0.0279 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.53 | mm | 0.0282 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.61 | mm | 0.0689 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
