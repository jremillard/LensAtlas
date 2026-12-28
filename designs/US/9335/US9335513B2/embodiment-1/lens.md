# Miniature camera lens, 6 elements, 5.72 mm, f/6

- lens: US9335513B2/embodiment-1
- source: US9335513B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.72
- f_number: 6
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
lenses". It has 6 elements and 12 aspheric surfaces. The focal length is 5.72 mm at f/6, with a half
field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.086509 | 2 | 1.535 / 56.3 | element 1, asphere |
| 2 | 1.204756 | 2.41 | air | asphere |
| 3 | 6.331207 | 0.7 | 1.65 / 21.4 | element 2, asphere |
| 4 | 3.699331 | 0.128 | air | asphere |
| 5 | infinity | 0.09 | air | stop |
| 6 | 10.808304 | 1.194 | 1.544 / 55.9 | element 3, asphere |
| 7 | 37.98431 | 0.31 | air | asphere |
| 8 | 2.448117 | 1.348 | 1.544 / 55.9 | element 4, asphere |
| 9 | -10.092182 | 0.15 | air | asphere |
| 10 | 3.081457 | 0.633 | 1.65 / 21.4 | element 5, asphere |
| 11 | 2.199585 | 0.941 | air | asphere |
| 12 | 2.348031 | 1.058 | 1.544 / 55.9 | element 6, asphere |
| 13 | 2.487015 | 0.55 | air | asphere |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.911 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.93309 | -2.21243E-03 | 2.12556E-03 | -3.87318E-04 | 1.8688E-05 | 0 |
| 2 | -2.83665 | 1.052E-01 | -2.77844E-02 | 2.08808E-03 | 1.67973E-05 | 0 |
| 3 | 15.7309 | -1.3084E-02 | -2.36645E-02 | -7.59805E-03 | 7.30841E-03 | 0 |
| 4 | 24.663 | 1.10753E-02 | -3.12519E-01 | 6.5935E-01 | -7.45752E-01 | 0 |
| 6 | -50 | 6.52771E-02 | -4.51043E-01 | 2.02606E+00 | -3.53581E+00 | 0 |
| 7 | -50 | -1.35568E-01 | 5.60962E-02 | -4.27656E-02 | 7.56635E-03 | 0 |
| 8 | -7.24415 | -4.52663E-02 | 6.73989E-03 | -5.40128E-03 | 0 | 0 |
| 9 | -14.1792 | -7.70699E-02 | 1.44426E-02 | -5.90824E-04 | 0 | 0 |
| 10 | -9.18189 | -6.29945E-02 | 7.32922E-03 | 2.76823E-03 | -5.80205E-04 | 0 |
| 11 | -9.13512 | -9.63288E-03 | 1.90708E-03 | 2.71157E-05 | -4.3823E-05 | -2.78886E-07 |
| 12 | -16.8561 | -1.16422E-02 | 3.51857E-04 | 3.38277E-04 | -3.60586E-05 | 0 |
| 13 | -44.7258 | -6.21272E-03 | -2.70674E-03 | 3.98475E-04 | -7.38041E-06 | -1.5393E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.72 | mm | 0.0229 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -25.41 | mm | 0.203 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.3 | mm | 0.122 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 27.34 | mm | 0.219 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.76 | mm | 0.0301 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.5 | mm | 0.132 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 20.96 | mm | 0.168 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
