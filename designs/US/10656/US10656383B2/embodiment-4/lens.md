# Wide-angle lens, 6 elements, 2.78 mm, f/1.8

- lens: US10656383B2/embodiment-4
- source: US10656383B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.78
- f_number: 1.8
- half_field_deg: 47.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.78 mm at f/1.8, with a half field of 47.7 degrees.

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
- Half field: 47.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.955 | 0.381 | 1.584 / 28.2 | element 1, asphere |
| 2 | -3.848 | 0.03 | air | asphere |
| 3 | 1.575 | 0.335 | 1.634 / 23.8 | element 2, asphere |
| 4 | 1.536 | 0.256 | air | asphere |
| 5 | infinity | 0.074 | air | stop in the patent, stop |
| 6 | 8.108 | 0.802 | 1.544 / 56 | element 3, asphere |
| 7 | -1.907 | 0.184 | air | asphere |
| 8 | -2.616 | 0.377 | 1.634 / 23.8 | element 4, asphere |
| 9 | 16.985 | 0.169 | air | asphere |
| 10 | 25.857 | 1.237 | 1.544 / 56 | element 5, asphere |
| 11 | -0.647 | 0.034 | air | asphere |
| 12 | -576.031 | 0.539 | 1.544 / 56 | element 6, asphere |
| 13 | 0.647 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -34.7 | 1.1654E-01 | -8.3571E-02 | 5.71E-02 | -2.3403E-02 | 5.2354E-03 | -5.0977E-04 | 0 |
| 2 | -69.796 | 9.4912E-02 | -7.7272E-02 | 8.2441E-02 | -5.3583E-02 | 1.6955E-02 | -2.0899E-03 | 0 |
| 3 | -1.0479 | -4.1238E-02 | -1.5962E-01 | 4.3579E-01 | -5.8996E-01 | 3.7879E-01 | -8.1921E-02 | 0 |
| 4 | -2.1112 | -1.1884E-01 | 4.7745E-01 | -1.7508E+00 | 4.8233E+00 | -7.176E+00 | 4.5798E+00 | 0 |
| 6 | 67.23 | -5.9095E-02 | 2.492E-01 | -1.3937E+00 | 3.3901E+00 | -4.4306E+00 | 2.2079E+00 | 0 |
| 7 | -0.022307 | -1.7569E-01 | -2.8477E-01 | 1.3417E+00 | -2.9665E+00 | 3.4707E+00 | -2.1183E+00 | 5.0876E-01 |
| 8 | 3.381 | -3.8977E-01 | 1.2779E-01 | 2.1948E-01 | -4.4977E-01 | 5.9313E-01 | -3.1953E-01 | 5.4226E-02 |
| 9 | 75.819 | -2.6378E-01 | 2.8497E-01 | -3.2883E-01 | 2.7157E-01 | -1.2629E-01 | 3.4686E-02 | -4.7403E-03 |
| 10 | -90 | -8.7487E-02 | 1.6889E-01 | -2.2295E-01 | 1.5554E-01 | -5.6734E-02 | 1.0532E-02 | -7.9444E-04 |
| 11 | -3.7746 | -1.6322E-01 | 2.0326E-01 | -1.6445E-01 | 8.2126E-02 | -2.3414E-02 | 3.6206E-03 | -2.4011E-04 |
| 12 | -90 | 3.662E-02 | -5.2839E-02 | 7.8507E-03 | 7.3382E-03 | -3.5461E-03 | 5.9556E-04 | -3.5341E-05 |
| 13 | -5.3845 | -1.125E-02 | -7.5004E-03 | 3.1407E-03 | -5.5668E-04 | 4.6957E-05 | -1.5003E-06 | -6.476E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.78 | mm | 0.0111 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 105.58 | mm | 0.845 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 41.75 | mm | 0.334 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.55 | mm | 0.0284 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.18 | mm | 0.00944 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.19 | mm | 0.00952 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
