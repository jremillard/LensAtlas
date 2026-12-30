# Wide-angle lens, 5 elements, 2.12 mm, f/2.15

- lens: US9417438B2/embodiment-9
- source: US9417438B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 2.15
- half_field_deg: 46.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.12 mm at f/2.15, with a half field of 46.3 degrees.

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
- Half field: 46.3 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -200, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.854 | 0.442 | 1.639 / 23.5 | element 1, asphere |
| 2 | 14.987 | 0.451 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | -28.886 | 0.478 | 1.544 / 55.9 | element 2, asphere |
| 5 | -41.5 | 0.03 | air | asphere |
| 6 | 2.392 | 0.419 | 1.639 / 23.5 | element 3, asphere |
| 7 | 4.064 | 0.075 | air | asphere |
| 8 | -4.251 | 1.16 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.572 | 0.074 | air | asphere |
| 10 | 1.361 | 0.31 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.485 | 0.7 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.423 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.2912E-01 | -4.7877E-02 | 4.0942E-02 | -9.1723E-03 | -8.9965E-04 | 2.6915E-03 | 0 |
| 2 | -28.871 | 2.3923E-01 | -1.7718E-01 | 1.9303E-01 | 5.8565E-02 | -1.3972E-01 | 4.5797E-02 | 0 |
| 4 | -33.063 | -8.7322E-02 | -2.7961E-01 | 1.3835E+00 | -6.8295E+00 | 0 | 0 | 0 |
| 5 | 50 | -2.6886E+00 | 9.0136E+00 | -1.9549E+01 | 2.3215E+01 | -1.4381E+01 | 0 | 0 |
| 6 | -66.561 | -1.916E+00 | 4.6498E+00 | -6.4659E+00 | 3.8288E+00 | -2.2262E+00 | 3.298E+00 | 0 |
| 7 | 11.974 | -2.4148E-01 | -5.8156E-01 | 2.3682E+00 | -3.5671E+00 | 2.4531E+00 | -6.3835E-01 | 0 |
| 8 | -76.55 | -2.3226E-02 | -4.1066E-01 | 1.6385E+00 | -2.381E+00 | 1.6232E+00 | -4.2683E-01 | 0 |
| 9 | -2.4305 | 3.078E-02 | -7.2879E-01 | 1.5394E+00 | -1.6084E+00 | 8.5506E-01 | -1.7403E-01 | 0 |
| 10 | -21.86 | -7.2591E-02 | -1.8415E-01 | 4.3472E-01 | -4.6549E-01 | 2.4888E-01 | -6.5704E-02 | 6.9194E-03 |
| 11 | -4.4814 | -1.9785E-01 | 1.8682E-01 | -1.2962E-01 | 5.1982E-02 | -1.2037E-02 | 1.5261E-03 | -8.5126E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 43.56 | mm | 0.348 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -177.01 | mm | 1.42 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.29 | mm | 0.0663 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.09 | mm | 0.00872 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.37 | mm | 0.011 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14 of surfaces 2, 5 are placed
  where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces,
  curved image surface.
