# Wide-angle lens, 6 elements, 1.97 mm, f/2.4

- lens: US9176300B2/embodiment-2
- source: US9176300B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.97
- f_number: 2.4
- half_field_deg: 61.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
device and vehicle photographing device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.97 mm at f/2.4, with a half field of 61.5 degrees.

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
- Half field: 61.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.609 | 0.714 | 1.497 / 81.3 | element 1, asphere |
| 2 | 1.699 | 2.889 | air | asphere |
| 3 | -5.006 | 2.326 | 1.507 / 70.5 | element 2, asphere |
| 4 | -5.405 | 0.319 | air | asphere |
| 5 | infinity | -0.166 | air | stop |
| 6 | 3.346 | 1.246 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.328 | 0.676 | air | asphere |
| 8 | -4.951 | 0.5 | 1.65 / 21.4 | element 4, asphere |
| 9 | 6.767 | 0.05 | air | asphere |
| 10 | 3.19 | 1.832 | 1.544 / 55.9 | element 5, asphere |
| 11 | -3.091 | 0.1 | air | asphere |
| 12 | -64.323 | 0.555 | 1.65 / 21.4 | element 6, asphere |
| 13 | 4.672 | 0.222 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 1.436 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -30.181 | 1.0822E-03 | -3.5888E-06 | -1.2965E-06 | 4.9671E-08 | 0 | 0 |
| 2 | -0.83689 | 2.2619E-03 | 5.5704E-04 | 2.3199E-04 | -4.6701E-05 | 0 | 0 |
| 3 | 1.6566 | -9.3831E-03 | 2.0406E-03 | 2.668E-04 | -5.554E-05 | 0 | 0 |
| 4 | -22.669 | 1.7807E-02 | 1.7131E-03 | 3.8719E-03 | -1.9734E-05 | 0 | 0 |
| 6 | 2.7586 | 1.2013E-02 | -6.6649E-03 | 1.5006E-03 | -5.1013E-04 | 0 | 0 |
| 7 | 0.35999 | -1.6687E-03 | -2.7252E-03 | 1.1217E-03 | 2.8161E-04 | 0 | 0 |
| 8 | -1.2751 | 4.3886E-02 | -3.3085E-02 | 3.3266E-03 | -4.3107E-04 | 0 | 0 |
| 9 | 3.8563 | 2.4144E-02 | -1.4713E-02 | 4.4803E-03 | -5.6828E-04 | 0 | 0 |
| 10 | -14.254 | 1.5627E-02 | -1.589E-02 | 1.0501E-02 | -1.9363E-03 | 0 | 0 |
| 11 | 0.08561 | 1.4074E-02 | -1.5002E-02 | 9.5485E-04 | 9.3348E-04 | 0 | 0 |
| 12 | -90 | -6.1008E-02 | -1.0361E-02 | 2.459E-03 | -1.0313E-04 | 2.6745E-04 | -1.7561E-05 |
| 13 | 3.5389 | -7.4511E-02 | 6.8223E-03 | 1.5262E-03 | -6.8184E-04 | 1.1174E-04 | -7.4617E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 139.41 | mm | 1.12 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.28 | mm | 0.0262 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.33 | mm | 0.0346 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.68 | mm | 0.0534 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
