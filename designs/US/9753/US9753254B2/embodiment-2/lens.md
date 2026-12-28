# Miniature camera lens, 4 elements, 7.03 mm, f/2.8

- lens: US9753254B2/embodiment-2
- source: US9753254B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.03
- f_number: 2.8
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 7.03 mm at f/2.8, with a half field of 18 degrees.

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
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.055 | 0.845 | 1.544 / 55.9 | element 1, asphere |
| 2 | -10.207 | 0.148 | air | asphere |
| 3 | infinity | 0.243 | air | stop |
| 4 | -1.787 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | -5.857 | 1.352 | air | asphere |
| 6 | -19.681 | 0.508 | 1.639 / 23.5 | element 3, asphere |
| 7 | -4.867 | 1.182 | air | asphere |
| 8 | 4.826 | 0.272 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.111 | 0.4 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.2 |  |
| 11 | infinity | 1.199 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.6497 | 2.2976E-02 | 9.7564E-04 | 7.0973E-04 | 1.1924E-04 | -6.5203E-05 | 0 |
| 2 | -24.566 | 1.7781E-02 | 1.3317E-03 | -2.2433E-03 | -4.9885E-04 | 3.3772E-04 | 0 |
| 4 | -1.0148 | 3.7108E-01 | -3.7797E-01 | 2.9617E-01 | -1.5239E-01 | 3.5831E-02 | 0 |
| 5 | -90 | 2.8788E-01 | -2.2844E-01 | 1.2343E-01 | -2.6923E-02 | -1.1434E-02 | 7.2199E-03 |
| 6 | -90 | 5.4143E-03 | -1.9638E-02 | 7.7725E-04 | -2.9101E-03 | 3.178E-03 | -1.471E-03 |
| 7 | -0.10287 | -1.108E-02 | -8.2367E-03 | -5.3901E-03 | 3.3907E-03 | -8.5369E-04 | -8.4646E-05 |
| 8 | -90 | -1.2974E-01 | 1.9217E-02 | 3.2823E-03 | -2.1164E-03 | 6.1922E-04 | -7.656E-05 |
| 9 | -12.325 | -8.4553E-02 | 1.7853E-02 | 8.4532E-04 | -1.2377E-03 | 2.877E-04 | -2.4626E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.03 | mm | 0.0281 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.12 | mm | 0.033 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.98 | mm | 0.0798 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.15 | mm | 0.0572 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
