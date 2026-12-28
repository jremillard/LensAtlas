# Miniature camera lens, 6 elements, 3.48 mm, f/2.25

- lens: US9304295B2/embodiment-1
- source: US9304295B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.48
- f_number: 2.25
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.48 mm at f/2.25, with a half field of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.615 | 0.265 | 1.535 / 56.3 | element 1, asphere |
| 2 | 3.299 | 0.059 | air | asphere |
| 3 | infinity | 0.013 | air | stop |
| 4 | 1.69 | 0.604 | 1.535 / 56.3 | element 2, asphere |
| 5 | -22.222 | 0.304 | air | asphere |
| 6 | -7.893 | 0.45 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.116 | 0.111 | air | asphere |
| 8 | -1.143 | 0.6 | 1.614 / 25.6 | element 4, asphere |
| 9 | -2.408 | 0.164 | air | asphere |
| 10 | 4.577 | 0.393 | 1.607 / 26.6 | element 5, asphere |
| 11 | 3.901 | 0.05 | air | asphere |
| 12 | 1.513 | 0.856 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.324 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.426 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -22.944 | -6.8954E-02 | 1.9297E-01 | -3.3662E-01 | 3.5256E-01 | -1.4099E-01 | 0 | 0 |
| 2 | -5.8988 | -4.9272E-01 | 1.2409E+00 | -2.1483E+00 | 2.259E+00 | -1.0137E+00 | 0 | 0 |
| 4 | 0.37232 | -4.8782E-01 | 9.0134E-01 | -1.6676E+00 | 1.7666E+00 | -1.0489E+00 | 1.3773E-01 | 0 |
| 5 | -10 | -1.467E-01 | -1.8517E-01 | 3.5582E-01 | -6.4283E-01 | 6.3077E-01 | -2.6431E-01 | 0 |
| 6 | 0.99575 | -1.423E-01 | -1.0721E-01 | 2.9455E-02 | 9.3318E-02 | -8.5079E-02 | 5.1979E-02 | 0 |
| 7 | 0.21115 | -1.9414E-01 | -3.7355E-02 | 2.0034E-01 | -1.4831E-01 | -2.472E-02 | 5.8899E-02 | 0 |
| 8 | -0.98415 | -1.2741E-01 | 7.1761E-02 | 4.1541E-01 | -8.0823E-01 | 6.1834E-01 | -1.6396E-01 | 0 |
| 9 | -1.2953 | -1.9677E-01 | 3.0672E-01 | -2.3159E-01 | 1.1391E-01 | -3.2704E-02 | 6.4351E-03 | 0 |
| 10 | -6.4675 | -1.0299E-02 | -1.3503E-01 | 1.0471E-01 | -4.7598E-02 | -6.6142E-04 | 4.2702E-03 | 0 |
| 11 | -8.3801 | 1.1333E-01 | -3.1087E-01 | 2.9507E-01 | -1.7352E-01 | 6.1105E-02 | -1.1337E-02 | 8.4312E-04 |
| 12 | -4.528 | -1.6057E-01 | 1.8198E-02 | 2.067E-02 | -9.7313E-03 | 2.1497E-03 | -2.6478E-04 | 1.1074E-05 |
| 13 | -1.7474 | -1.9699E-01 | 1.0587E-01 | -4.4086E-02 | 1.2957E-02 | -2.4237E-03 | 2.5292E-04 | -1.121E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.48 | mm | 0.0139 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23.28 | mm | 0.186 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.96 | mm | 0.0237 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.17 | mm | 0.0414 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.32 | mm | 0.0346 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -55.68 | mm | 0.445 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 34.18 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
