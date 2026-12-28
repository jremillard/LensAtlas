# Camera lens, 5 elements, 4.7 mm, f/2.8

- lens: US10359607B2/embodiment-7
- source: US10359607B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 2.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens assembly, imaging
apparatus and electronic device". It has 5 elements and 6 aspheric surfaces. The focal length is 4.7
mm at f/2.8, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.045 | 0.423 | 1.545 / 56.1 | element 1, asphere |
| 2 | 3.962 | 1.063 | air | asphere |
| 3 | infinity | 0.069 | air | stop |
| 4 | 9.317 | 2.043 | 1.729 / 54.7 | element 2 |
| 5 | -3.099 | 0.04 | air |  |
| 6 | 10.062 | 0.573 | 1.639 / 23.3 | element 3, asphere |
| 7 | 2.924 | 0.554 | air | asphere |
| 8 | -40.675 | 1.81 | 1.804 / 46.5 | element 4 |
| 9 | -4.346 | 0.838 | air |  |
| 10 | 5.098 | 0.931 | 1.639 / 23.3 | element 5, asphere |
| 11 | 1.937 | 0.7 | air | asphere |
| 12 | infinity | 0.27 | 1.517 / 64.2 |  |
| 13 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.7866 | 3.3665E-02 | 5.0629E-03 | -3.8695E-03 | 1.4875E-03 | -1.392E-04 | 0 | 0 |
| 2 | 6.3864 | 4.1485E-02 | 2.2799E-02 | -2.1916E-02 | 1.1589E-02 | -1.5205E-03 | 0 | 0 |
| 6 | 20.65 | -3.8669E-02 | 2.5928E-02 | -1.9201E-02 | 9.4567E-03 | -2.4788E-03 | 2.6182E-04 | 0 |
| 7 | 0.080748 | -4.6308E-02 | 2.6319E-02 | -1.3971E-02 | 5.0911E-03 | -1.0109E-03 | 8.3455E-05 | 0 |
| 10 | -5.8066 | -6.8113E-02 | 1.723E-02 | -5.2225E-03 | 1.2826E-03 | -2.2048E-04 | 2.2285E-05 | -9.2896E-07 |
| 11 | -5.4977 | -2.8941E-02 | 6.3891E-03 | -1.1188E-03 | 1.3257E-04 | -1.0313E-05 | 4.6884E-07 | -9.0329E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -22.73 | mm | 0.182 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.43 | mm | 0.0274 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.66 | mm | 0.0533 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.92 | mm | 0.0474 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.52 | mm | 0.0442 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
