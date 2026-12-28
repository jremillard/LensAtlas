# Telephoto lens, 4 elements, 18.25 mm, f/3.5

- lens: US12541080B2/embodiment-7
- source: US12541080B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.25
- f_number: 3.5
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly wherein
a total number of lens elements is four, imaging apparatus and electronic device". It has 4 elements
and 8 aspheric surfaces. The focal length is 18.25 mm at f/3.5, with a half field of 10.1 degrees.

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
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.725 | air | stop |
| 2 | 4.8835 | 1.685 | 1.545 / 56.1 | element 1, asphere |
| 3 | -58.7888 | 0.9 | air | asphere |
| 4 | -3.3754 | 1.312 | 1.639 / 23.5 | element 2, asphere |
| 5 | -21.0376 | 0.696 | air | asphere |
| 6 | 3.6921 | 0.658 | 1.66 / 20.4 | element 3, asphere |
| 7 | 4.1762 | 0.286 | air | asphere |
| 8 | infinity | -0.092 | air |  |
| 9 | 4.6475 | 1.203 | 1.587 / 28.3 | element 4, asphere |
| 10 | 6.2138 | 6.411 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 5.221 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0288709 | 5.4732957E-04 | -7.1676285E-05 | 1.0250907E-05 | -4.5426546E-06 | 7.9591753E-07 | -5.6906566E-08 | 0 |
| 3 | 0 | 6.9289483E-03 | -1.0255398E-03 | 8.3577644E-05 | -1.1718238E-05 | 4.4437911E-06 | -7.3802333E-07 | 3.5208686E-08 |
| 4 | -8.54342 | 9.095244E-03 | -2.7557159E-03 | 4.7658033E-04 | -2.2262259E-05 | -4.5666442E-06 | 6.3374157E-07 | -2.6828679E-08 |
| 5 | 50.3312 | 9.7409867E-03 | -2.3557073E-03 | -1.4302964E-05 | 1.8598904E-04 | -4.8203678E-05 | 5.3212892E-06 | -2.3144096E-07 |
| 6 | -5.45453 | -1.468745E-02 | 6.4309376E-03 | -1.9245974E-03 | 3.3514441E-04 | -2.4113641E-05 | 1.1989278E-06 | -1.3367191E-07 |
| 7 | -10.4991 | -3.317835E-02 | 1.7316442E-02 | -4.8237207E-03 | 5.5483658E-04 | 2.5712716E-05 | -8.3868843E-06 | 3.65039E-07 |
| 9 | 2.76619 | -4.1889514E-02 | 1.1137592E-02 | -2.0735121E-03 | -3.9290027E-04 | 2.1814611E-04 | -3.1899625E-05 | 1.5476062E-06 |
| 10 | 3.35843 | -8.5032788E-03 | -8.5024029E-04 | 3.7995195E-04 | -2.0171145E-04 | 5.8252659E-05 | -8.3503559E-06 | 4.621035E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.25 | mm | 0.073 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.35 | mm | 0.0668 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.48 | mm | 0.0518 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 31.33 | mm | 0.251 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 24.45 | mm | 0.196 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
