# Miniature camera lens, 5 elements, 8.36 mm, f/1.25

- lens: US9341820B2/embodiment-10
- source: US9341820B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.36
- f_number: 1.25
- half_field_deg: 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 8.36 mm at f/1.25, with a half field of 14.7 degrees.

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
- Half field: 14.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.032 | air | stop |
| 2 | 5.14 | 2.495 | 1.544 / 55.9 | element 1, asphere |
| 3 | -13.006 | 0.675 | air | asphere |
| 4 | -3.453 | 0.5 | 1.639 / 23.5 | element 2, asphere |
| 5 | -35.979 | 0.602 | air | asphere |
| 6 | -2.969 | 0.877 | 1.57 / 40 | element 3, asphere |
| 7 | -2.483 | 0.1 | air | asphere |
| 8 | 2.755 | 1.145 | 1.639 / 23.5 | element 4, asphere |
| 9 | 1.802 | 0.141 | air | asphere |
| 10 | 2.827 | 2.706 | 1.544 / 55.9 | element 5, asphere |
| 11 | 8.911 | 1.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1.035 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.0576 | 2.2615E-03 | -8.3279E-05 | -3.3604E-07 | 1.2613E-07 | -6.0907E-08 | 4.7826E-09 | -1.9154E-10 |
| 3 | -46.156 | 1.3207E-03 | -2.2269E-04 | -1.9315E-05 | 2.6321E-06 | -5.7185E-08 | -4.9423E-09 | 2.0235E-10 |
| 4 | -6.9174 | 8.0709E-03 | -2.4903E-03 | 3.4462E-04 | -3.3055E-05 | 1.9571E-06 | -5.0622E-08 | 9.7859E-11 |
| 5 | -50 | 4.2242E-03 | -1.7645E-03 | 1.4842E-04 | 1.5008E-06 | -9.6253E-07 | 4.9142E-08 | -4.083E-10 |
| 6 | -7.289 | -1.6151E-02 | 4.9827E-03 | -7.704E-04 | 8.1725E-05 | -5.2636E-06 | 1.5415E-07 | -6.644E-10 |
| 7 | -5.6125 | -9.3734E-03 | 2.862E-03 | -2.837E-04 | 8.5416E-06 | 1.5802E-06 | -2.0568E-07 | 7.0715E-09 |
| 8 | -2.7161 | -3.7064E-03 | 2.3848E-04 | -4.0129E-05 | -1.6591E-05 | 2.9199E-06 | -3.2716E-08 | -1.102E-08 |
| 9 | -4.9386 | 2.5436E-03 | 2.9722E-03 | -1.8309E-03 | 3.793E-04 | -3.0625E-05 | 3.7897E-07 | 3.8741E-08 |
| 10 | -2.3172 | -2.0893E-02 | 1.7072E-02 | -6.4662E-03 | 1.4417E-03 | -1.8181E-04 | 1.2134E-05 | -3.374E-07 |
| 11 | -0.91376 | 8.116E-03 | 3.925E-04 | -1.4665E-04 | 1.6024E-04 | -6.4921E-05 | 1.2488E-05 | -8.6998E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.36 | mm | 0.0334 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.11 | mm | 0.0569 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.01 | mm | 0.0481 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.09 | mm | 0.129 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.32 | mm | 0.123 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.58 | mm | 0.0526 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
