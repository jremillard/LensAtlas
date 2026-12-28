# Wide-angle lens, 9 elements, 3.67 mm, f/2.88

- lens: US9778446B2/example-2
- source: US9778446B2
- example: Example 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.88
- half_field_deg: 53.86
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
9 elements and 6 aspheric surfaces. The focal length is 3.67 mm at f/2.88, with a half field of
53.86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.86 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.9949 | 0.6 | 1.772499 / 49.6 | element 1 |
| 2 | 5.83 | 2.8 | air |  |
| 3 | 101.8888 | 0.3 | 1.882023 / 37.22 | element 2, asphere |
| 4 | 8.545 | 1.134 | air | asphere |
| 5 | 10 | 1.7 | 1.95906 / 17.47 | element 3 |
| 6 | 20.9586 | 13.611 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 6.0879 | 1.85 | 1.6935 / 53.2 | element 4, asphere |
| 9 | 789.6724 | 0.1 | air |  |
| 10 | 13.0285 | 1.61 | 1.592824 / 68.63 | element 5 |
| 11 | -115.2901 | 0.4 | 1.688931 / 31.07 | element 6 |
| 12 | 4.7527 | 0.743 | air |  |
| 13 | 5.5556 | 1.7 | 1.497103 / 81.56 | element 7, asphere |
| 14 | -11.5803 | 0.5 | air |  |
| 15 | -390.3287 | 0.9 | 1.820798 / 42.71 | element 8, asphere |
| 16 | 10 | 2.642 | air | asphere |
| 17 | 55.0097 | 2 | 1.733997 / 51.47 | element 9 |
| 18 | -13.7929 | 3.891 | air |  |
| 19 | infinity | 0.8 | 1.516798 / 64.2 |  |
| 20 | infinity | 0.501344 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.5363501E-04 | 5.879206E-04 | -6.5120668E-06 | -3.1732767E-05 | 5.6497972E-06 | -3.4227357E-07 | 1.0861575E-08 |
| 4 | 0 | -1.4324273E-04 | 3.0961027E-04 | 1.0481881E-04 | -9.1240495E-05 | 1.4766837E-05 | 1.2891637E-06 | -5.2232225E-07 |
| 8 | 0 | 0 | -3.2174105E-04 | 0 | -1.9924572E-05 | 0 | 2.5658341E-06 | 0 |
| 13 | 0 | 0 | -1.1772131E-03 | 0 | 2.4115861E-05 | 0 | -9.9095653E-06 | 0 |
| 15 | 0 | 0 | 2.100062E-03 | 0 | -1.691847E-04 | 0 | 1.8711665E-05 | 0 |
| 16 | 0 | 0 | 3.0324439E-03 | 0 | -1.7441006E-04 | 0 | 2.1053678E-05 | 0 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | -1.1561118E-08 | 2.9867554E-09 | -2.2980652E-10 |
| 4 | -9.0347882E-08 | 3.7812408E-08 | -3.0931686E-09 |
| 8 | -3.1930641E-07 | 0 | 1.3260881E-08 |
| 13 | 1.2417114E-06 | 0 | -5.4068767E-08 |
| 15 | -2.0270683E-06 | 0 | 6.7867056E-08 |
| 16 | -2.6260803E-06 | 0 | 1.0441408E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
