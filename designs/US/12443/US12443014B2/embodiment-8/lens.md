# Telephoto lens, 5 elements, 16.35 mm, f/3.52

- lens: US12443014B2/embodiment-8
- source: US12443014B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.35
- f_number: 3.52
- half_field_deg: 8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 16.35 mm at f/3.52, with a half field of 8 degrees.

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
- Half field: 8.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6 | air |  |
| 2 | 4.5641 | 1.189 | 1.562 / 44.6 | element 1, asphere |
| 3 | -27.3147 | 0.046 | air | asphere |
| 4 | 14.0163 | 0.501 | 1.587 / 28.3 | element 2, asphere |
| 5 | 3.8689 | 0.462 | air | asphere |
| 6 | infinity | -0.169 | air | stop |
| 7 | 10.6582 | 0.581 | 1.544 / 56 | element 3, asphere |
| 8 | -15.8067 | 0.761 | air | asphere |
| 9 | -1.6331 | 0.639 | 1.544 / 56 | element 4, asphere |
| 10 | -1.9431 | 0.035 | air | asphere |
| 11 | 9.0375 | 0.3 | 1.614 / 26 | element 5, asphere |
| 12 | 5.1041 | -0.05 | air | asphere |
| 13 | infinity | 0.505 | air |  |
| 14 | infinity | 16 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.077 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.41804 | -7.20144E-04 | -7.49168E-04 | 3.57614E-04 | -7.44131E-05 | 6.22386E-06 | 0 | 0 |
| 3 | 78.7205 | 8.17355E-03 | -3.0693E-03 | 5.43223E-04 | -5.04612E-05 | 5.77998E-06 | -3.46619E-07 | 0 |
| 4 | 28.5817 | -1.68133E-03 | 5.47467E-03 | -4.89041E-03 | 1.53234E-03 | -2.16544E-04 | 1.14017E-05 | 0 |
| 5 | -0.195043 | -7.45314E-03 | 6.58445E-03 | -4.83361E-03 | 8.64039E-04 | 1.88722E-04 | -8.31655E-05 | 8.94421E-06 |
| 7 | 13.2353 | 7.44681E-03 | -9.44673E-03 | 5.33432E-03 | -1.88629E-03 | 3.64209E-04 | -2.88972E-05 | 0 |
| 8 | -84.3834 | 1.15713E-03 | -2.75345E-03 | 3.46997E-03 | -2.00466E-03 | 5.24527E-04 | -5.20184E-05 | 0 |
| 9 | -2.8347 | -1.50391E-02 | 4.46162E-02 | -4.37774E-02 | 2.24096E-02 | -6.31251E-03 | 9.3072E-04 | -5.62454E-05 |
| 10 | -4.80927 | -1.8437E-02 | 3.47866E-02 | -3.36894E-02 | 1.75401E-02 | -4.935E-03 | 7.07482E-04 | -3.97604E-05 |
| 11 | 12.5347 | -6.79128E-02 | 2.10742E-02 | -1.17494E-02 | 7.08065E-03 | -2.66715E-03 | 5.11713E-04 | -3.82939E-05 |
| 12 | -24.6666 | -6.57569E-02 | 3.01357E-02 | -1.12324E-02 | 3.33832E-03 | -7.77377E-04 | 1.20373E-04 | -8.43522E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | -6.40945E-07 | 9.04587E-08 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.35 | mm | 0.0654 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.06 | mm | 0.0565 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.27 | mm | 0.0742 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.79 | mm | 0.0943 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -68.74 | mm | 0.55 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -19.68 | mm | 0.157 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
