# Miniature camera lens, 6 elements, 5.15 mm, f/3.2

- lens: US8520320B1/embodiment-6
- source: US8520320B1
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 3.2
- half_field_deg: 33.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.15 mm at f/3.2, with a
half field of 33.8 degrees.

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
- Half field: 33.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8303 | 1.185 | 1.544 / 55.9 | element 1, asphere |
| 2 | 43.4783 | 0.1 | air | asphere |
| 3 | 1.45546 | 0.31 | 1.607 / 26.6 | element 2, asphere |
| 4 | 0.89787 | 0.546 | air | asphere |
| 5 | infinity | 0.03 | air | stop |
| 6 | 3.3814 | 1.029 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.00201 | 0.394 | air | asphere |
| 8 | 4.172 | 0.357 | 1.634 / 23.8 | element 4, asphere |
| 9 | 2.53916 | 0.303 | air | asphere |
| 10 | -83.3333 | 0.568 | 1.544 / 55.9 | element 5, asphere |
| 11 | 18.8679 | 0.582 | air | asphere |
| 12 | -1.7247 | 0.801 | 1.53 / 55.8 | element 6, asphere |
| 13 | -3.9494 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.04718 | -2.17012E-02 | -4.41988E-03 | -2.38211E-05 | 3.06559E-04 | -2.15113E-05 | -2.1043E-06 | 0 |
| 2 | -50 | -4.45617E-02 | 7.89316E-03 | -5.23895E-04 | 9.02895E-06 | 0 | 0 | 0 |
| 3 | -0.1817 | -7.98794E-02 | -5.574E-03 | 9.20063E-03 | -4.49552E-03 | 0 | 0 | 0 |
| 4 | -0.0862386 | -1.45956E-01 | -5.57595E-02 | -1.12545E-02 | -1.66448E-02 | 0 | 0 | 0 |
| 6 | 5.14144 | -3.56516E-02 | -6.1344E-02 | 1.58454E-01 | -2.74934E-01 | 1.69417E-01 | 0 | 0 |
| 7 | -0.0517013 | -1.475E-01 | 7.26353E-02 | -5.95215E-02 | 1.35776E-02 | 0 | 0 | 0 |
| 8 | 3.0022 | -2.8734E-01 | 5.04236E-02 | -6.1423E-02 | 8.55692E-02 | -7.14523E-02 | 2.58273E-02 | 0 |
| 9 | 0.440286 | -1.71335E-01 | 1.63639E-02 | 3.56915E-02 | -3.14071E-02 | 1.41808E-02 | -2.42668E-03 | 0 |
| 10 | 50 | -3.35086E-02 | -1.38308E-02 | 6.5459E-03 | 2.48983E-03 | 9.85721E-04 | -1.0295E-03 | 1.55565E-04 |
| 11 | -50 | -2.63165E-02 | -1.84343E-02 | 7.61041E-03 | -1.01003E-03 | 0 | 0 | 0 |
| 12 | -0.388369 | 9.24109E-02 | -2.14115E-02 | 4.6412E-03 | -2.00729E-04 | -2.26665E-05 | 0 | 0 |
| 13 | -9.48854 | -1.17215E-01 | 2.18395E-02 | 2.89703E-03 | -1.95947E-03 | 3.95522E-04 | -2.78993E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.64 | mm | 0.0611 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.89 | mm | 0.0391 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.18 | mm | 0.0894 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -28.22 | mm | 0.226 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.6 | mm | 0.0528 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
