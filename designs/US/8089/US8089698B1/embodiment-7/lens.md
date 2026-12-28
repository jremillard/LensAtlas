# Wide-angle lens, 4 elements, 0.54 mm, f/2.6

- lens: US8089698B1/embodiment-7
- source: US8089698B1
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.54
- f_number: 2.6
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide-angle optical lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 0.54 mm at f/2.6, with a half field
of 80 degrees.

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
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.123 | 2.451 | 1.543 / 56.5 | element 1, asphere |
| 2 | 0.6725 | 1.911 | air | asphere |
| 3 | 1.79688 | 2.592 | 1.634 / 23.8 | element 2, asphere |
| 4 | 4.2191 | 0.148 | air | asphere |
| 5 | 25.0942 | 0.686 | 1.514 / 56.8 | element 3, asphere |
| 6 | -1.63153 | 0.002 | air | asphere |
| 7 | infinity | 0.202 | air | stop |
| 8 | 3.6376 | 0.653 | 1.514 / 56.8 | element 4, asphere |
| 9 | -1.01683 | 0.283 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.72962 | -8.06756E-04 | 8.30786E-06 | 4.07527E-08 | -1.02947E-09 |
| 2 | -0.921576 | 6.67318E-03 | -1.40909E-02 | 1.73873E-03 | -5.12654E-04 |
| 3 | -0.154291 | 3.93636E-03 | -1.09593E-03 | 4.03086E-04 | -7.83518E-05 |
| 4 | 39.5465 | 1.72763E-01 | -2.19001E-01 | 5.04804E-01 | 0 |
| 5 | 0 | -1.45419E-01 | -1.77245E-02 | -2.2786E-01 | 0 |
| 6 | 0.950659 | -2.29613E-01 | 3.22294E-03 | 6.20637E-01 | 1.88804E+00 |
| 8 | 0 | -2.46907E-01 | -6.57568E-02 | -2.75238E-01 | -1.44056E-01 |
| 9 | 0 | 1.77563E-01 | -4.09523E-02 | -1.07186E-01 | -6.19004E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.54 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.31 | mm | 0.0105 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.49 | mm | 0.0279 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.62 | mm | 0.013 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
