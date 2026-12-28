# Miniature camera lens, 6 elements, 4.09 mm, f/2.53

- lens: US10495850B2/embodiment-5
- source: US10495850B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: 2.53
- half_field_deg: 42.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The
focal length is 4.09 mm at f/2.53, with a half field of 42.8 degrees.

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
- Half field: 42.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.486 | 0.6 | 1.589 / 61.3 | element 1 |
| 2 | 2.484 | 1.572 | air |  |
| 3 | 5.22 | 2.81 | 1.788 / 47.5 | element 2 |
| 4 | -8.498 | 0.038 | air |  |
| 5 | infinity | 0.04 | air | stop |
| 6 | 8.842 | 0.401 | 1.642 / 22.5 | element 3, asphere |
| 7 | 2.527 | 0.239 | air | asphere |
| 8 | 5.166 | 1.701 | 1.544 / 56 | element 4, asphere |
| 9 | -2.261 | 0.04 | air | asphere |
| 10 | 2.394 | 0.445 | 1.566 / 37.4 | element 5, asphere |
| 11 | 1.847 | 1.541 | air | asphere |
| 12 | -178.571 | 0.46 | 1.614 / 26 | element 6, asphere |
| 13 | 3.993 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.407 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | -49.573 | -6.6354E-02 | 2.78E-02 | -8.9884E-03 | 0 | 0 | 0 | 0 |
| 7 | -1.4436 | -6.7866E-02 | 5.8504E-03 | 3.0653E-02 | -2.4379E-02 | 6.1145E-03 | 0 | 0 |
| 8 | -41.395 | 3.9213E-02 | -3.8969E-02 | 2.3461E-02 | -6.3476E-03 | 6.859E-04 | 0 | 0 |
| 9 | -0.78579 | 8.8971E-04 | -7.8166E-03 | 5.4549E-03 | -2.5857E-03 | 5.9483E-04 | -2.7E-05 | 0 |
| 10 | -4.3884 | -4.9648E-03 | -1.0471E-02 | 3.8122E-03 | -1.5016E-03 | 3.6088E-04 | -3.5484E-05 | 0 |
| 11 | -1.6536 | -2.6337E-02 | 4.5244E-03 | -2.3282E-03 | 8.8988E-04 | -1.6904E-04 | 1.5614E-05 | -5.6727E-07 |
| 12 | -90 | -6.8975E-02 | 1.3667E-02 | -2.1905E-03 | 5.6965E-04 | -1.3557E-04 | 1.8967E-05 | -1.0533E-06 |
| 13 | -17.549 | -3.7159E-02 | 6.0236E-03 | -6.1848E-04 | 2.1759E-05 | 2.9732E-06 | -4.3636E-07 | 1.9684E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.32 | mm | 0.0666 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.51 | mm | 0.0361 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.66 | mm | 0.0453 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.14 | mm | 0.0251 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.23 | mm | 0.162 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.36 | mm | 0.0509 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
