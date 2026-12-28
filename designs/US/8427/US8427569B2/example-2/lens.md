# Miniature camera lens, 5 elements, 5.54 mm, f/2.88

- lens: US8427569B2/example-2
- source: US8427569B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.54
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus, and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.54 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.72 | 0.96 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -23.558 | 0.03 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | 47.467 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.945 | 0.61 | air | asphere |
| 6 | -6.119 | 0.64 | 1.632 / 23.4 | element 3, asphere |
| 7 | -5.324 | 0.36 | air | asphere |
| 8 | -1.991 | 0.68 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.322 | 0.45 | air | asphere |
| 10 | -14.605 | 0.5 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 2.385 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.662708 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.053402 | -4.5821E-03 | -4.1569E-03 | -3.1982E-03 | 6.0924E-04 | -7.3947E-04 | -5.563E-04 |
| 2 | 30 | -1.1722E-02 | 6.4982E-03 | 1.3633E-03 | -7.2007E-03 | -1.5553E-03 | 1.9025E-03 |
| 4 | -30 | 3.2885E-03 | 4.4481E-02 | -1.9144E-02 | 7.8797E-03 | -3.7681E-04 | 1.0763E-04 |
| 5 | -0.65507 | 2.9332E-02 | 5.5075E-02 | -2.1644E-02 | 1.0862E-02 | 2.076E-02 | -1.001E-03 |
| 6 | 7.0484 | -6.005E-02 | -2.7703E-02 | 7.265E-03 | -5.1157E-03 | -4.3306E-03 | -6.8395E-03 |
| 7 | 11.434 | -1.9137E-02 | -9.5346E-03 | 4.5815E-03 | 1.8352E-05 | -9.8397E-04 | 2.0748E-04 |
| 8 | -1.5781 | -6.3011E-03 | 1.7851E-03 | 8.1541E-04 | 4.5137E-05 | -1.2833E-05 | -3.3164E-06 |
| 9 | -2.8206 | -3.6014E-02 | 1.75E-02 | -2.7665E-03 | 3.5659E-04 | -1.2952E-05 | -4.4673E-06 |
| 10 | 14.737 | -3.9323E-02 | 1.029E-02 | -5.2607E-04 | -1.9505E-04 | 3.7292E-05 | -1.9742E-06 |
| 11 | -13.974 | -3.9548E-02 | 6.8986E-03 | -9.0503E-04 | 8.031E-05 | -5.931E-06 | 2.7988E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.54 | mm | 0.0222 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.66 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 3.528 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
