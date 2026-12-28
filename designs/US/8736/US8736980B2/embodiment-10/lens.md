# Wide-angle lens, 5 elements, 1.54 mm, f/2.3

- lens: US8736980B2/embodiment-10
- source: US8736980B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.54
- f_number: 2.3
- half_field_deg: 48.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 1.54 mm at f/2.3, with a half field of 48.4
degrees.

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
- Half field: 48.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.731 | 0.581 | 1.634 / 23.8 | element 1, asphere |
| 2 | -59.524 | 0.426 | air | asphere |
| 3 | -1.528 | 0.258 | 1.535 / 56.3 | element 2, asphere |
| 4 | -1.193 | -0.064 | air | asphere |
| 5 | infinity | 0.094 | air | stop |
| 6 | 1.863 | 1.052 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.737 | 0.188 | air | asphere |
| 8 | -0.317 | 0.23 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.046 | 0.041 | air | asphere |
| 10 | 0.52 | 0.443 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.2 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.204 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20 | 1.8954E-01 | -6.6375E-02 | 1.2372E-02 | 1.3775E-02 | -7.3463E-03 | 1.4901E-03 | 0 |
| 2 | -20 | 4.2345E-01 | 1.5545E-01 | -1.2216E-02 | -4.4387E-01 | 1.0914E+00 | 2.7019E+00 | 0 |
| 3 | -11.136 | -1.692E-01 | -2.35E+00 | 9.5345E+00 | -3.9678E+01 | 3.5927E+01 | 9.494E-07 | 0 |
| 4 | -5.2209 | -7.2327E-01 | -2.051E+00 | 1.458E+01 | -4.6267E+01 | 3.7781E+01 | 4.113E-08 | 0 |
| 6 | -4.3278 | -4.9488E-01 | 2.3877E+00 | -3.2048E+01 | 2.0032E+02 | -6.365E+02 | 8.1414E+02 | 0 |
| 7 | -9.403 | -2.7126E+00 | 9.1517E+00 | -2.3447E+01 | 3.5857E+01 | -2.9594E+01 | 1.0523E+01 | 0 |
| 8 | -3.0657 | -3.2998E+00 | 1.8977E+01 | -5.7194E+01 | 9.486E+01 | -7.9654E+01 | 2.5993E+01 | 0 |
| 9 | 0.045086 | -6.9521E-01 | 6.7261E+00 | -1.5894E+01 | 2.085E+01 | -1.4694E+01 | 4.3976E+00 | 0 |
| 10 | -6.7859 | 3.3847E-02 | -4.5252E-01 | 7.8604E-01 | -8.0728E-01 | 4.7166E-01 | -1.4131E-01 | 1.6972E-02 |
| 11 | -0.66939 | -2.1912E-01 | -2.5706E-01 | 6.0389E-01 | -6.0628E-01 | 3.2565E-01 | -9.2184E-02 | 1.0795E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.54 | mm | 0.00616 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.04 | mm | 0.0803 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.01 | mm | 0.0641 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.13 | mm | 0.00904 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.81 | mm | 0.00648 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.37 | mm | 0.011 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
