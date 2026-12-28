# Camera lens, 4 elements, 12.26 mm, f/3.15

- lens: US12541080B2/embodiment-9
- source: US12541080B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.26
- f_number: 3.15
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly wherein a
total number of lens elements is four, imaging apparatus and electronic device". It has 4 elements
and 8 aspheric surfaces. The focal length is 12.26 mm at f/3.15, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.459 | air | stop |
| 2 | 4.0496 | 1.729 | 1.545 / 56.1 | element 1, asphere |
| 3 | 30.3592 | 1.042 | air | asphere |
| 4 | -2.8902 | 1.133 | 1.66 / 20.4 | element 2, asphere |
| 5 | -99.046 | 0.199 | air | asphere |
| 6 | 1.9693 | 0.485 | 1.669 / 19.5 | element 3, asphere |
| 7 | 2.3322 | 0.426 | air | asphere |
| 8 | infinity | -0.152 | air |  |
| 9 | 3.7932 | 0.988 | 1.587 / 28.3 | element 4, asphere |
| 10 | 8.3147 | 6.411 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 1.021 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.684354 | 1.2487347E-03 | -2.0433807E-04 | 6.5887631E-05 | -1.7708486E-05 | 1.7573912E-06 | -9.4204518E-08 | 0 |
| 3 | -4.99986 | 5.7085665E-03 | -2.0171099E-03 | 1.1529652E-03 | -5.2318239E-04 | 1.4432597E-04 | -2.261737E-05 | 1.5199613E-06 |
| 4 | -14.5672 | -4.9020065E-03 | 1.3606891E-02 | -8.7525314E-03 | 3.5191197E-03 | -8.7617612E-04 | 1.2205678E-04 | -7.1962682E-06 |
| 5 | -99 | -1.6176068E-02 | 1.8464152E-02 | -9.0700798E-03 | 2.5858182E-03 | -4.0674408E-04 | 2.6461763E-05 | 2.2474131E-07 |
| 6 | -6.24954 | -1.4689728E-03 | -1.4041519E-02 | 1.2461106E-02 | -6.263827E-03 | 1.7576044E-03 | -2.5984746E-04 | 1.5967365E-05 |
| 7 | -7.2602 | -7.098344E-03 | -8.5438993E-03 | 8.2667129E-03 | -3.9601389E-03 | 1.00837E-03 | -1.2639044E-04 | 6.4033066E-06 |
| 9 | 1.44123 | -3.9928258E-02 | 1.1411205E-02 | -6.4055184E-03 | 2.5279501E-03 | -7.088132E-04 | 1.1701387E-04 | -8.0406275E-06 |
| 10 | 0.491521 | -9.521004E-03 | 8.1192313E-04 | -1.1012309E-03 | 4.5446288E-04 | -1.0881458E-04 | 1.4410038E-05 | -8.2315242E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.26 | mm | 0.049 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.38 | mm | 0.067 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.53 | mm | 0.0362 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.32 | mm | 0.0986 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.99 | mm | 0.0879 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
