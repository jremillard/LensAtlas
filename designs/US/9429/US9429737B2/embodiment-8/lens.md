# Miniature camera lens, 6 elements, 3.63 mm, f/2.4

- lens: US9429737B2/embodiment-8
- source: US9429737B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 2.4
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.63 mm at f/2.4, with a half field
of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.352 | 0.33 | 1.566 / 61.1 | element 1, asphere |
| 2 | 11.624 | 0.039 | air | asphere |
| 3 | infinity | 0.039 | air | stop |
| 4 | 2.448 | 0.358 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.806 | 0.254 | air | asphere |
| 6 | -66.196 | 0.405 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.73 | 0.247 | air | asphere |
| 8 | -0.905 | 0.285 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.434 | 0.03 | air | asphere |
| 10 | 1.26 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | 4.436 | 0.422 | air | asphere |
| 12 | 2.78 | 1.005 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.649 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.372 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.7194 | -2.8508E-02 | 2.595E-02 | -3.7787E-02 | 4.9944E-02 | -2.537E-02 | 0 | 0 |
| 2 | -20 | -2.4761E-01 | 7.2404E-01 | -1.3053E+00 | 1.3461E+00 | -6.0736E-01 | 0 | 0 |
| 4 | -5.8614 | -2.9014E-01 | 7.2707E-01 | -1.4862E+00 | 1.4898E+00 | -7.9996E-01 | 0 | 0 |
| 5 | -3.7713 | -2.3899E-01 | -5.775E-02 | 1.483E-02 | -2.8004E-01 | 4.1709E-01 | -1.7952E-01 | 0 |
| 6 | -20 | -1.6338E-01 | -1.3753E-01 | -4.4621E-02 | 2.467E-01 | -2.1857E-01 | 1.5519E-01 | 0 |
| 7 | -1.9327 | -1.4872E-01 | -1.4627E-01 | 2.7935E-02 | 1.6575E-01 | -1.8298E-01 | 9.2114E-02 | 0 |
| 8 | -4.525 | -3.6769E-01 | 3.875E-02 | 5.6229E-01 | -6.5083E-01 | 4.6041E-01 | -1.5086E-01 | 0 |
| 9 | 2.4065 | -2.9794E-01 | 3.0649E-01 | 7.9559E-03 | -9.7567E-02 | 9.1247E-02 | -2.3962E-02 | 0 |
| 10 | -9.5599 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -20 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.8042 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.21 | mm | 0.0657 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.7 | mm | 0.0696 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.38 | mm | 0.059 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.43 | mm | 0.0194 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.17 | mm | 0.0254 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.98 | mm | 0.0878 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
