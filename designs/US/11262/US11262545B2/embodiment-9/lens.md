# Telephoto lens, 6 elements, 12.09 mm, f/3.05

- lens: US11262545B2/embodiment-9
- source: US11262545B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.09
- f_number: 3.05
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 12.09 mm at f/3.05, with a half field of 11.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.8 | 1.517 / 64.2 |  |
| 2 | infinity | 1.2 | air |  |
| 3 | infinity | -0.548 | air |  |
| 4 | 4.041 | 2.157 | 1.544 / 56 | element 1, asphere |
| 5 | 76.835 | 0.035 | air | asphere |
| 6 | 6.426 | 0.356 | 1.583 / 30.2 | element 2, asphere |
| 7 | 2.353 | 0.112 | air | asphere |
| 8 | 4.059 | 0.7 | 1.544 / 56 | element 3, asphere |
| 9 | -11.419 | -0.027 | air | asphere |
| 10 | infinity | 0.079 | air | stop |
| 11 | 13.084 | 1.058 | 1.583 / 30.2 | element 4, asphere |
| 12 | 2.221 | 0.278 | air | asphere |
| 13 | 64.839 | 0.961 | 1.679 / 18.4 | element 5, asphere |
| 14 | -16.336 | 0.142 | air | asphere |
| 15 | 2.725 | 0.395 | 1.614 / 26 | element 6, asphere |
| 16 | 3.161 | 0.2 | air | asphere |
| 17 | infinity | 0.3 | 1.517 / 64.2 |  |
| 18 | infinity | 5.653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 1.1976 | -2.2756E-03 | -2.4167E-04 | -1.0344E-05 | 5.2751E-06 | -1.4023E-06 | 0 | 0 |
| 5 | 10 | 9.1717E-03 | -1.9156E-03 | 1.1728E-03 | -3.896E-04 | 2.1439E-05 | 0 | 0 |
| 6 | 9.8016 | -3.6481E-02 | 1.8393E-02 | -8.0153E-03 | 1.51E-03 | -1.5701E-04 | 0 | 0 |
| 7 | 0.57415 | -5.5584E-02 | 2.7666E-02 | -1.3996E-02 | 2.7544E-03 | -3.4812E-04 | 0 | 0 |
| 8 | 0 | 1.2503E-02 | -2.2218E-03 | 5.7148E-05 | 3.4151E-05 | -1.1351E-04 | 0 | 0 |
| 9 | 0 | -7.142E-03 | -1.7364E-03 | 7.4E-04 | 4.8608E-04 | -1.6206E-04 | 0 | 0 |
| 11 | -1 | -4.937E-02 | 1.0094E-02 | 7.8516E-04 | -2.9692E-04 | 1.8899E-05 | 0 | 0 |
| 12 | -2.6674 | 1.7393E-02 | -1.6967E-02 | 1.3482E-02 | -4.5864E-03 | 6.6567E-04 | 0 | 0 |
| 13 | 90 | 1.0002E-01 | -5.6506E-02 | 3.5304E-02 | -1.5296E-02 | 3.3691E-03 | -2.8133E-04 | 0 |
| 14 | -1 | 6.7777E-02 | -5.1802E-02 | 5.4264E-02 | -2.7463E-02 | 5.7346E-03 | -3.1979E-04 | 0 |
| 15 | -9.9774 | -1.0389E-02 | -5.7016E-02 | 6.1382E-02 | -3.0489E-02 | 6.2473E-03 | -2.4162E-04 | -6.3592E-05 |
| 16 | -15.333 | -3.4803E-02 | -1.6464E-02 | 1.5985E-02 | -4.4964E-03 | -1.7956E-03 | 1.1924E-03 | -1.8856E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.09 | mm | 0.0484 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.76 | mm | 0.0621 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.59 | mm | 0.0527 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.59 | mm | 0.0447 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.77 | mm | 0.0382 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 19.3 | mm | 0.154 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 23.96 | mm | 0.192 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
