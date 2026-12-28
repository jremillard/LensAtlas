# Camera lens, 5 elements, 13.05 mm, f/3.52

- lens: US12443014B2/embodiment-6
- source: US12443014B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.05
- f_number: 3.52
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
13.05 mm at f/3.52, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.303 | air |  |
| 2 | 7.5113 | 1.073 | 1.587 / 28.3 | element 1, asphere |
| 3 | -5.6018 | 0.197 | air | asphere |
| 4 | -90.3042 | 0.426 | 1.587 / 28.3 | element 2, asphere |
| 5 | 2.641 | 0.502 | air | asphere |
| 6 | infinity | -0.165 | air | stop |
| 7 | 4.4395 | 0.947 | 1.544 / 56 | element 3, asphere |
| 8 | 33.3097 | 0.537 | air | asphere |
| 9 | -1.9652 | 0.997 | 1.544 / 56 | element 4, asphere |
| 10 | -1.8284 | 0.035 | air | asphere |
| 11 | 15.2807 | 0.304 | 1.669 / 19.5 | element 5, asphere |
| 12 | 7.2373 | -0.2 | air | asphere |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 15.5 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.039 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 7.4813 | 1.00441E-03 | 1.769E-03 | -2.52732E-04 | 2.8674E-05 | 1.42675E-06 | 0 | 0 |
| 3 | -41.2221 | 6.49441E-03 | 7.32355E-04 | -3.09922E-04 | 3.20241E-04 | -1.12684E-04 | 1.04734E-05 | 0 |
| 4 | -68.6219 | 3.27444E-02 | -4.83839E-02 | 2.74934E-02 | -7.63317E-03 | 8.72115E-04 | -2.29045E-05 | 0 |
| 5 | -0.807657 | 3.03109E-02 | -4.78746E-02 | -4.47381E-03 | 4.12409E-02 | -3.6609E-02 | 1.85742E-02 | -5.91105E-03 |
| 7 | 2.25701 | 2.01165E-02 | -1.43744E-02 | -1.20297E-02 | 1.22792E-02 | -3.63876E-03 | 3.45065E-04 | 0 |
| 8 | -90 | -3.95789E-03 | 1.12269E-02 | -1.29729E-02 | 5.83698E-03 | -1.26239E-03 | 1.0235E-04 | 0 |
| 9 | -3.95251 | -9.08208E-03 | 1.68084E-02 | -1.33763E-02 | 7.17063E-03 | -2.14846E-03 | 3.74164E-04 | -2.88393E-05 |
| 10 | -3.27796 | -1.61803E-02 | -1.56382E-03 | 4.42596E-03 | -2.32381E-03 | 9.54602E-04 | -2.34117E-04 | 2.44355E-05 |
| 11 | -33.2808 | -9.68814E-02 | 3.09843E-02 | -8.57914E-03 | 4.68117E-03 | -1.81464E-03 | 3.26825E-04 | -2.1514E-05 |
| 12 | -90 | -8.66105E-02 | 3.60767E-02 | -1.29167E-02 | 4.84398E-03 | -1.33244E-03 | 1.99766E-04 | -1.19507E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 1.07051E-03 | -8.27559E-05 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.05 | mm | 0.0522 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.31 | mm | 0.0745 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.53 | mm | 0.108 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.87 | mm | 0.167 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
