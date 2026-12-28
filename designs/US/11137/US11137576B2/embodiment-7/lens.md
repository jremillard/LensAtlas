# Wide-angle lens, 8 elements, 0.95 mm, f/1.3

- lens: US11137576B2/embodiment-7
- source: US11137576B2
- example: Embodiment 7, TABLE-US-00030 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.95
- f_number: 1.3
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 8 elements and 14 aspheric surfaces. The
focal length is 0.95 mm at f/1.3, with a half field of 75 degrees.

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
| 1 | 8.157 | 0.506 | 1.639 / 55.4 | element 1 |
| 2 | 1.497 | 1.572 | air |  |
| 3 | -1.79 | 1.113 | 1.544 / 56 | element 2, asphere |
| 4 | -1.399 | 0.099 | air | asphere |
| 5 | 1.77 | 0.474 | 1.544 / 56 | element 3, asphere |
| 6 | 4.704 | -0.015 | air | asphere |
| 7 | infinity | 0.393 | air | stop |
| 8 | 1.582 | 0.582 | 1.544 / 56 | element 4, asphere |
| 9 | -1.77 | 0.061 | air | asphere |
| 10 | -0.924 | 0.206 | 1.66 / 20.4 | element 5, asphere |
| 11 | -8.496 | 0.03 | air | asphere |
| 12 | 2.446 | 0.264 | 1.544 / 56 | element 6, asphere |
| 13 | 1.731 | 0.048 | air | asphere |
| 14 | 193.096 | 0.315 | 1.544 / 56 | element 7, asphere |
| 15 | -0.834 | 0.02 | air | asphere |
| 16 | 0.616 | 0.15 | 1.534 / 55.9 | element 8, asphere |
| 17 | 0.429 | 0.3 | air | asphere |
| 18 | infinity | 0.145 | 1.517 / 64.2 |  |
| 19 | infinity | 0.239 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -2.1685 | -4.1865E-02 | 4.7373E-02 | -1.219E-02 | 5.6481E-04 | 0 |
| 4 | 0.20949 | 2.1003E-01 | -3.0037E-02 | 3.1169E-02 | 1.3711E-02 | 0 |
| 5 | 1.2043 | -4.7135E-02 | 4.3628E-02 | -6.2507E-02 | 0 | 0 |
| 6 | 24.835 | -4.9439E-01 | 4.6321E-01 | -2.7257E-01 | 0 | 0 |
| 8 | -5.8656 | -1.398E-01 | 2.8497E-03 | -2.2811E-01 | 1.659E-01 | 0 |
| 9 | -1.1755 | -4.1408E-01 | 5.8551E-01 | 4.8796E-01 | -1.9397E+00 | 1.1995E+00 |
| 10 | -5.949 | -1.0896E-01 | -5.4572E-01 | 3.0143E+00 | -4.7345E+00 | 2.3636E+00 |
| 11 | 56.151 | 1.0633E+00 | -3.7499E+00 | 8.1599E+00 | -8.3542E+00 | 3.0202E+00 |
| 12 | -1.8967 | -3.4854E-01 | -4.6475E-01 | 3.2032E+00 | -3.5114E+00 | 1.0195E+00 |
| 13 | -0.040305 | 3.0892E-01 | -4.5815E+00 | 8.8148E+00 | -6.5073E+00 | 1.6598E+00 |
| 14 | 90 | 1.6401E+00 | -7.8603E+00 | 1.4646E+01 | -1.2228E+01 | 3.7538E+00 |
| 15 | -9.7341 | -2.1087E-01 | 5.8406E-01 | 1.1872E-01 | -4.3673E-01 | 1.3435E-01 |
| 16 | -4.1304 | -8.0464E-01 | 1.0741E+00 | -8.535E-01 | 3.5925E-01 | -5.8642E-02 |
| 17 | -3.6284 | -5.145E-01 | 6.1666E-01 | -4.802E-01 | 2.0717E-01 | -3.9845E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.96 | mm | 0.0237 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.87 | mm | 0.047 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.94 | mm | 0.0395 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.64 | mm | 0.0131 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.59 | mm | 0.0127 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.5 | mm | 0.1 | printed | TABLE-US-00030 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.53 | mm | 0.0122 | printed | TABLE-US-00030 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -3.66 | mm | 0.0293 | printed | TABLE-US-00030 or the text next to it |
| ih | image height of the chief ray, magnitude | 75.0 deg | 1.47 | mm | 0.0294 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: image height.
