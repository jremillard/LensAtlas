# Telephoto lens, 4 elements, 13.54 mm, f/3.96

- lens: US11940597B2/embodiment-3
- source: US11940597B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.54
- f_number: 3.96
- half_field_deg: 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens system,
imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 13.54 mm at f/3.96, with a half field of 8.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.466 | air |  |
| 2 | 3.352 | 2.5 | 1.534 / 56 | element 1, asphere |
| 3 | 100 | 0.15 | air | asphere |
| 4 | -19.324 | 0.952 | 1.669 / 19.5 | element 2, asphere |
| 5 | 9.135 | 0.162 | air | asphere |
| 6 | infinity | 1.348 | air | stop |
| 7 | 9.172 | 1 | 1.704 / 14 | element 3, asphere |
| 8 | 100 | 0.054 | air | asphere |
| 9 | infinity | 0.119 | air |  |
| 10 | -11.885 | 1.043 | 1.639 / 23.3 | element 4, asphere |
| 11 | 9.842 | 1.5 | air | asphere |
| 12 | infinity | 2.8 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.113 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.074671 | -2.1079E-04 | 3.2173E-06 | 2.8121E-06 | -6.859E-06 | 2.6795E-06 | -3.4309E-07 | 0 |
| 3 | 0 | 9.2412E-03 | -3.4865E-03 | 1.3122E-03 | 9.4108E-04 | -1.5055E-03 | 8.3135E-04 | -1.7677E-04 |
| 4 | 0 | 7.008E-03 | -5.8614E-03 | 5.9631E-03 | -4.2249E-03 | 1.9194E-03 | -3.8499E-04 | -2.9186E-06 |
| 5 | -3.215 | -6.7604E-04 | -3.0851E-03 | 5.8295E-03 | -5.4802E-03 | 2.9898E-03 | -6.8007E-04 | -6.5703E-06 |
| 7 | 0 | -8.0245E-03 | -3.5856E-03 | 5.0568E-03 | -7.9177E-03 | 9.9165E-03 | -6.4463E-03 | 1.5965E-03 |
| 8 | 0 | -5.4629E-03 | -3.0597E-02 | 6.2123E-02 | -9.2284E-02 | 9.2755E-02 | -5.083E-02 | 1.1227E-02 |
| 10 | 0 | -1.5498E-02 | -3.1572E-02 | 6.5914E-02 | -9.5345E-02 | 9.3974E-02 | -5.1043E-02 | 1.1235E-02 |
| 11 | 0 | -1.2332E-02 | -6.8675E-04 | 2.8672E-03 | -2.1179E-03 | 1.0625E-03 | -4.0833E-04 | 7.9216E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.54 | mm | 0.0542 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.43 | mm | 0.0514 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.15 | mm | 0.0732 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.28 | mm | 0.114 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.27 | mm | 0.0662 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
