# Miniature camera lens, 6 elements, 6.11 mm, f/2.1

- lens: US10782505B2/embodiment-5
- source: US10782505B2
- example: Embodiment 5, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.11
- f_number: 2.1
- half_field_deg: 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 6.11 mm at f/2.1, with a half field of 19.7 degrees.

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
- Half field: 19.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.59 | air | stop |
| 2 | 2.001 | 0.176 | 1.545 / 56 | element 1, asphere |
| 3 | 1.852 | 0.019 | air | asphere |
| 4 | 1.656 | 1.102 | 1.545 / 56 | element 2, asphere |
| 5 | -12.629 | 0.207 | air | asphere |
| 6 | 105.753 | 0.216 | 1.688 / 18.7 | element 3, asphere |
| 7 | 3.257 | 0.611 | air | asphere |
| 8 | 18.407 | 0.232 | 1.544 / 56 | element 4, asphere |
| 9 | 3.735 | 0.712 | air | asphere |
| 10 | -10.203 | 0.495 | 1.688 / 18.7 | element 5, asphere |
| 11 | -3.871 | 0.924 | air | asphere |
| 12 | -3.126 | 0.301 | 1.534 / 55.9 | element 6, asphere |
| 13 | -26.637 | 0.278 | air | asphere |
| 14 | infinity | 0.102 | 1.517 / 64.2 |  |
| 15 | infinity | 0.416 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.34755 | -1.9752E-03 | 4.3369E-03 | 1.2596E-03 | 3.4002E-04 | -6.9981E-04 | 0 | 0 |
| 3 | -0.18281 | 1.0401E-02 | -4.0659E-02 | 4.7444E-02 | -1.8086E-02 | 1.4057E-03 | 0 | 0 |
| 4 | 0.010323 | 1.2072E-02 | -4.5312E-02 | 3.8229E-02 | -1.3155E-02 | 1.8481E-04 | 3.3685E-04 | 0 |
| 5 | -90 | -1.6784E-02 | 1.5765E-02 | 2.7856E-03 | -7.7414E-03 | 2.4432E-03 | 6.9461E-05 | 0 |
| 6 | -65.735 | -1.1005E-01 | 2.5024E-01 | -1.564E-01 | 1.8075E-02 | 1.9089E-02 | -5.472E-03 | 0 |
| 7 | -35.792 | 3.1402E-02 | 1.2039E-01 | 7.6367E-02 | -1.6332E-01 | 8.3971E-02 | 0 | 0 |
| 8 | 2.2728 | -1.1651E-01 | 2.6839E-01 | -1.6116E-01 | 3.01E-02 | 1.1755E-02 | -5.3477E-03 | 0 |
| 9 | -30.531 | -1.6991E-02 | 1.5787E-01 | -6.5293E-02 | -3.0079E-02 | 3.8093E-02 | -1.1115E-02 | 0 |
| 10 | 38.81 | -6.1389E-02 | -3.2044E-02 | 2.7393E-02 | -2.4002E-02 | 5.2993E-03 | -1.3836E-03 | 0 |
| 11 | 4.3885 | -3.2645E-02 | -2.0953E-02 | 1.5463E-02 | -8.652E-03 | 1.3712E-03 | -1.2212E-04 | 2.6258E-05 |
| 12 | -8.0952 | -1.2019E-01 | 3.3627E-02 | 6.6521E-03 | -9.7286E-03 | 3.518E-03 | -5.2513E-04 | 5.8744E-06 |
| 13 | -26.636 | -1.1438E-01 | 3.7021E-02 | -7.4968E-03 | -1.2315E-04 | 3.7273E-04 | -7.833E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.11 | mm | 0.0244 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -78.76 | mm | 0.63 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.76 | mm | 0.0221 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.89 | mm | 0.0391 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.66 | mm | 0.0693 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.79 | mm | 0.0703 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.66 | mm | 0.0533 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A16 of surfaces 11, 12, 13 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- The blank cells of the A16 row are lost in the patent text; surfaces 12, 13 were found from the
  sharpness of the image.
