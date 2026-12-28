# Miniature camera lens, 5 elements, 2.38 mm, f/1.78

- lens: US9250420B2/embodiment-8
- source: US9250420B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.38
- f_number: 1.78
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.38 mm at f/1.78, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.096 | air | stop |
| 2 | 1.626 | 0.342 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.475 | 0.025 | air | asphere |
| 4 | infinity | 0.127 | air |  |
| 5 | -62.637 | 0.309 | 1.535 / 55.7 | element 2, asphere |
| 6 | -1.261 | 0.03 | air | asphere |
| 7 | -2.563 | 0.15 | 1.634 / 23.8 | element 3, asphere |
| 8 | 5.414 | 0.223 | air | asphere |
| 9 | -1.036 | 0.445 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.82 | 0.03 | air | asphere |
| 11 | 1.021 | 0.32 | 1.634 / 23.8 | element 5, asphere |
| 12 | 0.879 | 0.8 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.9519 | 1.164E-02 | 5.999E-03 | -1.5214E+00 | 4.4143E+00 | -5.8941E+00 | 0 | 0 |
| 3 | -0.80711 | -1.1483E-01 | 4.4619E-02 | -2.6798E+00 | 3.3975E+00 | -1.6654E+00 | 0 | 0 |
| 5 | 1 | -4.182E-02 | -1.8498E-01 | -2.312E+00 | 3.5831E+00 | 1.3747E+00 | -3.0894E+00 | 0 |
| 6 | -7.3958 | -1.6302E-01 | -2.7721E+00 | 2.6684E+01 | -1.2703E+02 | 3.1989E+02 | -3.8998E+02 | 1.8214E+02 |
| 7 | -9.9657 | -4.5092E-01 | 2.1458E-02 | 7.4189E-01 | -1.9508E+00 | 5.9837E+00 | -5.1797E+00 | 6.503E-11 |
| 8 | -90 | -3.0674E-01 | 4.6677E-01 | -1.2922E+00 | 2.5293E+00 | -2.366E+00 | 8.5381E-01 | -9.4548E-11 |
| 9 | -1.8784 | 2.4318E-01 | -3.8301E-01 | -1.6006E+00 | 8.0573E+00 | -1.034E+01 | 4.3871E+00 | -1.1127E-01 |
| 10 | -1.244 | 1.9637E-01 | -1.4671E+00 | 5.9954E+00 | -1.4937E+01 | 2.1955E+01 | -1.6156E+01 | 4.5946E+00 |
| 11 | -1.8749 | -2.1854E-01 | 2.9421E-01 | -2.872E-01 | 1.8283E-01 | -7.0998E-02 | 1.4995E-02 | -1.3087E-03 |
| 12 | -4.3028 | 2.5919E-02 | -1.0328E-02 | -2.6851E-02 | 3.1572E-02 | -1.5526E-02 | 3.5854E-03 | -3.1915E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.38 | mm | 0.00952 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.27 | mm | 0.0422 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.72 | mm | 0.0218 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.19 | mm | 0.0335 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -80.05 | mm | 0.64 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -79.354): weak element (f5 -80.05); rounded table
  values give -79.35.
