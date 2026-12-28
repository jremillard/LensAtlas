# Miniature camera lens, 5 elements, 3.29 mm, f/2.4

- lens: US8531786B2/table-4
- source: US8531786B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.29
- f_number: 2.4
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical system for imaging pickup".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.29 mm at f/2.4, with a half field
of 34.1 degrees.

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
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.036 | air | stop |
| 2 | 2.60497 | 0.735 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.98338 | 0.15 | air | asphere |
| 4 | -12.0973 | 0.245 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.69784 | 0.397 | air | asphere |
| 6 | -9.5183 | 0.389 | 1.634 / 23.8 | element 3, asphere |
| 7 | -28.9352 | 0.119 | air | asphere |
| 8 | -3.5561 | 0.685 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.74307 | 0.231 | air | asphere |
| 10 | -61.6143 | 0.347 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.82063 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.237 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -25.1219 | 1.03528E-01 | -3.21309E-01 | 2.89546E-01 | -3.28673E-01 | 4.67871E-02 | -2.44535E-02 |
| 3 | -6.18551 | -1.21947E-01 | -1.02647E-01 | 5.89428E-02 | 1.71423E-02 | -8.08678E-02 | 9.99005E-03 |
| 4 | 3 | -6.42311E-02 | -1.30442E-01 | 4.23469E-01 | -7.21205E-01 | 8.2678E-01 | -3.883E-01 |
| 5 | -11.3175 | -6.06786E-02 | -6.52542E-02 | 1.53736E-01 | -3.94231E-01 | 3.72224E-01 | -1.46766E-01 |
| 6 | 3 | -1.84648E-01 | -1.31409E-01 | 2.75344E-01 | -3.66226E-01 | 1.69011E-01 | -1.3302E-11 |
| 7 | -1 | -1.11992E-01 | -9.37303E-02 | 1.25484E-01 | -6.61474E-02 | 4.5706E-02 | -9.90717E-03 |
| 8 | 6.08615 | 3.79604E-02 | 7.41536E-02 | -2.14415E-01 | 2.99317E-01 | -1.73542E-01 | 3.74546E-02 |
| 9 | -3.36558 | -1.23868E-01 | 1.71181E-01 | -1.21236E-01 | 6.68802E-02 | -1.67334E-02 | 1.06166E-03 |
| 10 | -1 | -3.87886E-02 | -6.03147E-02 | 3.9588E-02 | -6.72586E-03 | -2.18669E-03 | 7.09323E-04 |
| 11 | -5.91779 | -9.36696E-02 | 3.14019E-02 | -1.09469E-02 | 2.18529E-03 | -2.87776E-04 | 1.5459E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.29 | mm | 0.0132 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.46 | mm | 0.0277 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -22.55 | mm | 0.18 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.59 | mm | 0.0127 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.53 | mm | 0.0122 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
