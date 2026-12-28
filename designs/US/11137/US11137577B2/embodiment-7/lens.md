# Miniature camera lens, 6 elements, 5.32 mm, f/2.35

- lens: US11137577B2/embodiment-7
- source: US11137577B2
- example: Embodiment 7, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.32
- f_number: 2.35
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.32 mm at f/2.35, with a half field of 28.2 degrees.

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
- Half field: 28.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.522 | air | stop |
| 2 | 1.499 | 0.801 | 1.545 / 56.1 | element 1, asphere |
| 3 | -22.879 | 0.172 | air | asphere |
| 4 | -8.6 | 0.15 | 1.639 / 23.3 | element 2, asphere |
| 5 | 2.939 | 0.334 | air | asphere |
| 6 | infinity | 0.177 | air |  |
| 7 | 9.089 | 0.289 | 1.669 / 19.4 | element 3, asphere |
| 8 | -200 | 1.03 | air | asphere |
| 9 | 3.375 | 0.443 | 1.544 / 56 | element 4, asphere |
| 10 | 2.084 | 0.378 | air | asphere |
| 11 | 200 | 0.466 | 1.566 / 37.4 | element 5, asphere |
| 12 | -200 | 0.207 | air | asphere |
| 13 | -2.316 | 0.349 | 1.639 / 23.2 | element 6, asphere |
| 14 | -3.871 | 0.15 | air | asphere |
| 15 | infinity | 0.145 | 1.517 / 64.2 |  |
| 16 | infinity | 0.083 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.27447 | 9.7071E-03 | 9.8405E-03 | -6.333E-03 | 6.849E-03 | 0 | 0 | 0 |
| 3 | -99 | 2.3701E-02 | 2.81E-02 | -4.7414E-02 | 4.3263E-02 | -1.7934E-02 | 0 | 0 |
| 4 | -73.424 | 2.4849E-02 | 1.2703E-01 | -2.0296E-01 | 1.4531E-01 | -5.2026E-02 | 0 | 0 |
| 5 | -26.312 | 1.3954E-01 | 9.7669E-02 | -2.6621E-01 | 4.9442E-01 | -4.4476E-01 | 1.7242E-01 | 0 |
| 7 | 55.828 | -1.2486E-01 | 9.6491E-02 | -3.5031E-02 | 9.0581E-02 | -4.9338E-02 | 0 | 0 |
| 8 | 45.846 | -9.2174E-02 | 4.0627E-02 | 1.2473E-01 | -1.9159E-01 | 1.8656E-01 | -6.612E-02 | 0 |
| 9 | -2.242 | -1.9733E-01 | 8.088E-02 | -1.1805E-01 | 7.7647E-02 | -2.0456E-02 | 1.9503E-03 | 0 |
| 10 | -16.669 | -2.8584E-02 | -5.2936E-02 | 3.625E-02 | -1.9045E-02 | 7.2934E-03 | -1.4587E-03 | 1.1034E-04 |
| 11 | -69.742 | -1.3825E-01 | 1.183E-01 | -4.9561E-02 | 1.0482E-02 | -9.1376E-04 | -7.9979E-06 | 4.0467E-06 |
| 12 | -99 | 9.6152E-02 | -1.6214E-01 | 9.5745E-02 | -2.4925E-02 | 1.8203E-03 | 4.0971E-04 | -8.6846E-05 |
| 13 | -17.577 | 2.2334E-01 | -2.5295E-01 | 1.3519E-01 | -3.9198E-02 | 6.3833E-03 | -5.5062E-04 | 1.9581E-05 |
| 14 | -23.017 | 4.1556E-02 | -7.2118E-02 | 4.2708E-02 | -1.218E-02 | 1.8866E-03 | -1.5411E-04 | 5.2136E-06 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 4.6821E-06 |
| 13 | 0 |
| 14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.32 | mm | 0.0213 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.61 | mm | 0.0209 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.41 | mm | 0.0273 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13 | mm | 0.104 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.4 | mm | 0.0912 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 176.74 | mm | 1.41 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.89 | mm | 0.0791 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
