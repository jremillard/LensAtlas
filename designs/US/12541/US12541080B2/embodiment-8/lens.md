# Telephoto lens, 4 elements, 19.34 mm, f/3.8

- lens: US12541080B2/embodiment-8
- source: US12541080B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.34
- f_number: 3.8
- half_field_deg: 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly wherein
a total number of lens elements is four, imaging apparatus and electronic device". It has 4 elements
and 8 aspheric surfaces. The focal length is 19.34 mm at f/3.8, with a half field of 9.5 degrees.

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
- Half field: 9.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.674 | air | stop |
| 2 | 4.6575 | 2.2 | 1.534 / 56 | element 1, asphere |
| 3 | -35.9002 | 0.437 | air | asphere |
| 4 | -3.0743 | 1.394 | 1.669 / 19.5 | element 2, asphere |
| 5 | -17.929 | 0.041 | air | asphere |
| 6 | 3.1643 | 0.853 | 1.669 / 19.5 | element 3, asphere |
| 7 | 9.4178 | 0.104 | air | asphere |
| 8 | infinity | 0.567 | air |  |
| 9 | -5.2822 | 1.03 | 1.614 / 25.6 | element 4, asphere |
| 10 | -19.3425 | 6.411 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 5.848 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.480938 | 3.1359896E-04 | -1.7892383E-04 | -3.3565624E-06 | 3.7690834E-06 | -8.4326086E-07 | 4.1913643E-08 | 0 |
| 3 | 69.7476 | 1.6750973E-02 | -6.9771525E-03 | 1.5323703E-03 | -2.1360528E-04 | 2.4991094E-05 | -3.5676402E-06 | 2.6537595E-07 |
| 4 | -11.9706 | 1.6314266E-02 | -8.6343986E-03 | 2.8935999E-03 | -6.2744936E-04 | 9.2827509E-05 | -9.4058545E-06 | 4.7317003E-07 |
| 5 | 49.6496 | 1.2625311E-02 | -6.8483613E-03 | 2.0243088E-03 | -2.5398632E-04 | 2.3629282E-06 | 1.5655723E-06 | -3.360668E-08 |
| 6 | -5.76419 | -1.4047248E-02 | 5.867901E-03 | -2.3816928E-03 | 4.9323604E-04 | 1.2169729E-05 | -1.8147011E-05 | 1.8190152E-06 |
| 7 | -12.6903 | -1.9831947E-02 | 1.0146324E-02 | -4.6081093E-03 | 1.1353431E-03 | -8.3120376E-05 | -1.3318446E-05 | 1.9857787E-06 |
| 9 | -29.6435 | -3.012321E-02 | 1.2397627E-02 | -6.1215903E-03 | 2.0808928E-03 | -4.5456215E-04 | 5.6035522E-05 | -3.0306617E-06 |
| 10 | -99 | -5.0239549E-04 | -2.0900636E-04 | 8.7039594E-05 | -3.9314591E-05 | 8.6484035E-06 | -9.1418944E-07 | 3.6388728E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.34 | mm | 0.0774 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.86 | mm | 0.0629 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.76 | mm | 0.0461 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.75 | mm | 0.054 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.17 | mm | 0.0974 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
