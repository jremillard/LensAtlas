# Miniature camera lens, 5 elements, 4.43 mm, f/2

- lens: US10852514B2/embodiment-8
- source: US10852514B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.43
- f_number: 2
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.43 mm at f/2, with a half field of 40.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.412 | air | stop |
| 2 | 1.815 | 0.692 | 1.545 / 56.1 | element 1, asphere |
| 3 | 8.895 | 0.116 | air | asphere |
| 4 | 8.567 | 0.18 | 1.688 / 18.7 | element 2, asphere |
| 5 | 3.664 | 0.205 | air | asphere |
| 6 | infinity | 0.165 | air |  |
| 7 | infinity | 0.691 | 1.544 / 56 | element 3, asphere |
| 8 | -14.251 | 0.478 | air | asphere |
| 9 | -38.875 | 0.828 | 1.544 / 56 | element 4, asphere |
| 10 | -2.954 | 1.164 | air | asphere |
| 11 | -3.193 | 0.426 | 1.544 / 56 | element 5, asphere |
| 12 | 3.637 | 0.25 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.196 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.8419 | -1.3593E-02 | -3.4E-03 | 1.2806E-03 | -1.2189E-02 | 1.2019E-02 | -5.1786E-03 | 0 |
| 3 | 54.064 | -6.9227E-02 | 8.8024E-02 | -6.1411E-02 | 5.6983E-03 | 1.6893E-02 | -9.5471E-03 | 0 |
| 4 | -63.988 | -1.4251E-01 | 2.9312E-01 | -2.9316E-01 | 1.8238E-01 | -6.8471E-02 | 1.1876E-02 | 0 |
| 5 | -8.8619 | -9.2592E-02 | 2.6912E-01 | -3.2809E-01 | 3.2398E-01 | -2.4009E-01 | 1.0935E-01 | -1.8878E-02 |
| 7 | 0 | -8.9506E-02 | 8.5243E-02 | -2.6813E-01 | 4.9771E-01 | -5.4626E-01 | 3.0598E-01 | -6.8121E-02 |
| 8 | 0 | -5.6718E-02 | -6.2399E-02 | 1.428E-01 | -1.9518E-01 | 1.4818E-01 | -5.9986E-02 | 1.0219E-02 |
| 9 | 60 | -3.1643E-02 | -6.1878E-02 | 1.0999E-01 | -1.7049E-01 | 1.6812E-01 | -1.0292E-01 | 3.7959E-02 |
| 10 | -6.1344 | -1.9916E-02 | -2.1619E-02 | 2.4826E-02 | -2.0852E-02 | 1.1265E-02 | -3.3587E-03 | 5.4069E-04 |
| 11 | -1.0437 | -6.3853E-02 | 4.4361E-03 | 9.8785E-03 | -3.8875E-03 | 7.3571E-04 | -8.2046E-05 | 5.4879E-06 |
| 12 | -0.13218 | -6.3903E-02 | 1.2602E-02 | -1.7247E-03 | 1.5806E-04 | -1.2003E-05 | 7.7429E-07 | -3.0891E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -7.6919E-03 | 6.5628E-04 |
| 10 | -4.3834E-05 | 1.3705E-06 |
| 11 | -2.0375E-07 | 3.223E-09 |
| 12 | 5.6112E-10 | -5.5522E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.43 | mm | 0.0177 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.05 | mm | 0.0324 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.45 | mm | 0.0756 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 26.19 | mm | 0.21 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.83 | mm | 0.0466 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.06 | mm | 0.0245 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
