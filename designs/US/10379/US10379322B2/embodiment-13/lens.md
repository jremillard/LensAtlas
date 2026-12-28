# Miniature camera lens, 5 elements, 8.63 mm, f/2.8

- lens: US10379322B2/embodiment-13
- source: US10379322B2
- example: Embodiment 13, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.63
- f_number: 2.8
- half_field_deg: 16.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.63 mm at f/2.8, with a half field of 16.9 degrees.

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
- Half field: 16.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.517 / 64.2 |  |
| 2 | infinity | 0.2 | air |  |
| 3 | 2.514 | 1.311 | 1.497 / 81.6 | element 1, asphere |
| 4 | 7.685 | 0.244 | air | asphere |
| 5 | infinity | -0.005 | air | stop |
| 6 | 6.806 | 0.25 | 1.582 / 30.2 | element 2, asphere |
| 7 | 2.462 | 0.325 | air | asphere |
| 8 | 9.837 | 0.445 | 1.582 / 30.2 | element 3, asphere |
| 9 | -9.12 | 0.04 | air | asphere |
| 10 | -18.525 | 0.464 | 1.544 / 56 | element 4, asphere |
| 11 | -2.617 | 0.04 | air | asphere |
| 12 | 5.002 | 0.586 | 1.566 / 37.4 | element 5, asphere |
| 13 | 1.532 | 0.6 | air | asphere |
| 14 | infinity | 5 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.623 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.54272 | 1.7448E-03 | 2.0474E-03 | -2.5482E-03 | 9.0922E-04 | -1.9897E-04 | 0 | 0 |
| 4 | -98.612 | 9.3726E-03 | -2.7056E-03 | -3.3363E-03 | -4.2243E-04 | 2.8991E-04 | 0 | 0 |
| 6 | -73.457 | -1.2377E-01 | 1.4078E-01 | -7.8449E-02 | 2.5884E-02 | -4.679E-03 | 3.5024E-04 | 0 |
| 7 | -9.6813 | -1.2453E-01 | 1.2648E-01 | -4.9782E-02 | 7.057E-03 | 3.1127E-03 | -1.0729E-03 | 9.822E-05 |
| 8 | -6.5422 | -4.9434E-02 | -4.3786E-03 | 2.1379E-02 | -1.4491E-02 | 4.2505E-03 | -5.2894E-04 | 3.2343E-05 |
| 9 | -23.193 | 3.5157E-02 | -1.2133E-01 | 1.2488E-01 | -6.8992E-02 | 2.0573E-02 | -3.2905E-03 | 2.2689E-04 |
| 10 | -96.418 | 7.427E-02 | -1.487E-01 | 1.4348E-01 | -6.7685E-02 | 1.7197E-02 | -2.3366E-03 | 1.3934E-04 |
| 11 | -22.204 | 2.2763E-02 | -7.7349E-02 | 1.0549E-01 | -6.1029E-02 | 1.9801E-02 | -3.2134E-03 | 2.1778E-04 |
| 12 | -38.593 | 3.9882E-02 | -1.7675E-01 | 2.258E-01 | -1.5469E-01 | 5.9284E-02 | -1.1652E-02 | 9.3372E-04 |
| 13 | -7.6938 | 5.3167E-02 | -1.3189E-01 | 1.5033E-01 | -1.038E-01 | 4.2261E-02 | -9.2246E-03 | 8.3163E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.63 | mm | 0.0345 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.93 | mm | 0.0554 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.76 | mm | 0.0541 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.2 | mm | 0.0656 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.54 | mm | 0.0443 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.16 | mm | 0.0333 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
