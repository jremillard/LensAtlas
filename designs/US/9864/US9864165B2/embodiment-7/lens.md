# Miniature camera lens, 5 elements, 6 mm, f/2.7

- lens: US9864165B2/embodiment-7
- source: US9864165B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.7
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 6 mm at f/2.7, with a half field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.512 | air | stop |
| 2 | 1.39 | 0.761 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.965 | 0.2 | air | asphere |
| 4 | 10.132 | 0.323 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.62 | 0.395 | air | asphere |
| 6 | 3.635 | 0.386 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.225 | 0.248 | air | asphere |
| 8 | 29.292 | 0.354 | 1.65 / 21.4 | element 4, asphere |
| 9 | -12.645 | 0.733 | air | asphere |
| 10 | -2.589 | 1 | 1.65 / 21.4 | element 5, asphere |
| 11 | -6.262 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.2239 | 1.425E-01 | -5.7129E-02 | 7.7263E-02 | -7.333E-02 | 4.0621E-02 | -7.5905E-03 |
| 3 | 15.29 | -1.1301E-01 | 2.6651E-01 | -4.2341E-01 | 4.2572E-01 | -2.2888E-01 | 4.9695E-02 |
| 4 | 79.629 | -1.566E-01 | 5.1464E-01 | -8.5096E-01 | 9.4572E-01 | -6.0571E-01 | 1.5376E-01 |
| 5 | 7.0171 | -7.4315E-02 | 3.2404E-01 | -2.1687E-01 | 2.1269E-01 | -1.7233E-01 | 8.6732E-02 |
| 6 | -90 | -2.9217E-02 | 1.3065E-02 | 1.6035E-01 | -1.1342E-01 | 1.9941E-02 | 0 |
| 7 | -16.462 | -1.028E-01 | 5.355E-02 | 8.6923E-02 | 1.6726E-02 | -4.5035E-02 | 0 |
| 8 | 90 | -6.8136E-02 | -1.7039E-01 | 2.6702E-01 | -3.9797E-02 | -6.8867E-02 | 2.4255E-02 |
| 9 | 89.547 | 2.5566E-02 | -1.2301E-01 | 1.9962E-01 | -1.2208E-01 | 3.2143E-02 | -3.2206E-03 |
| 10 | 2.2965 | -6.7369E-02 | 3.0913E-02 | -1.2877E-02 | 9.551E-03 | -3.6212E-03 | 1.1188E-03 |
| 11 | 5.1296 | -8.7911E-02 | 2.9413E-02 | -1.1019E-02 | 2.9822E-03 | -5.0165E-04 | 3.3399E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.53 | mm | 0.0442 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.66 | mm | 0.0933 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.64 | mm | 0.109 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.61 | mm | 0.0609 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
