# Miniature camera lens, 3 elements, 6.408 mm, f/1.6

- lens: US10859799B2/embodiment-6
- source: US10859799B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.408
- f_number: 1.6
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 6.408 mm at
f/1.6, with a half field of 25 degrees.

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
- Half field: 25.0014 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.828 | air | stop |
| 2 | 2.543498707 | 1.307 | 1.544 / 55.96 | element 1, asphere |
| 3 | 5.839979159 | 1.275 | air | asphere |
| 4 | -5.212892642 | 0.328 | 1.643 / 22.47 | element 2, asphere |
| 5 | 17.51212856 | 0.458 | air | asphere |
| 6 | 1.492846474 | 0.75 | 1.584 / 29.89 | element 3, asphere |
| 7 | 2.353112269 | 1.983 | air | asphere |
| 8 | infinity | 0.5 | 1.517 / 64.13 |  |
| 9 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1245295 | -6.015389E-03 | 7.426505E-03 | -7.768166E-03 | 4.251496E-03 | -1.34825E-03 | 2.25955E-04 | -1.614157E-05 |
| 3 | 0.000000002620513 | 1.061205E-03 | 1.553492E-03 | -2.373867E-03 | 1.310521E-03 | -4.489397E-04 | 6.587337E-05 | -3.486592E-06 |
| 4 | 0 | -8.093541E-02 | 1.040768E-01 | -7.136908E-02 | 3.432147E-02 | -1.041187E-02 | 1.761587E-03 | -1.293205E-04 |
| 5 | 0 | -2.051245E-01 | 2.213637E-01 | -1.6166E-01 | 8.563444E-02 | -2.886311E-02 | 5.520032E-03 | -4.507251E-04 |
| 6 | -1.436301 | -1.117759E-01 | 6.382562E-02 | -3.492408E-02 | 1.323012E-02 | -3.088356E-03 | 3.970516E-04 | -2.136946E-05 |
| 7 | -4.701137 | 1.096538E-02 | -2.190254E-02 | 8.149526E-03 | -1.496251E-03 | 8.158644E-05 | 1.174799E-05 | -1.366671E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.40786 | mm | 0.0256 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.242 | mm | 0.0579 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.168 | mm | 0.0493 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.255 | mm | 0.042 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
