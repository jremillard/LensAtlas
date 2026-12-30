# Wide-angle lens, 6 elements, 2 mm, f/2.6

- lens: US9602731B2/embodiment-2
- source: US9602731B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 2.6
- half_field_deg: 74.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens assembly,
image capturing device and vehicle photographing terminal". It has 6 elements and 12 aspheric
surfaces. The focal length is 2 mm at f/2.6, with a half field of 74.5 degrees.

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
- Half field: 74.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.555 | 0.531 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.389 | 1.442 | air | asphere |
| 3 | -6.708 | 1.465 | 1.583 / 30.2 | element 2, asphere |
| 4 | -2.86 | 0.119 | air | asphere |
| 5 | -3.594 | 0.5 | 1.514 / 56.8 | element 3, asphere |
| 6 | -5.885 | -0.016 | air | asphere |
| 7 | infinity | 0.311 | air | stop |
| 8 | 1.617 | 1.448 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.344 | 0.117 | air | asphere |
| 10 | -1.013 | 0.5 | 1.633 / 23.4 | element 5, asphere |
| 11 | -8.071 | 0.388 | air | asphere |
| 12 | 1.863 | 0.742 | 1.53 / 55.8 | element 6, asphere |
| 13 | 2.37 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.644 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.77577 | -1.3883E-02 | 2.0332E-03 | -1.348E-04 | 4.1148E-06 | 0 | 0 |
| 2 | -0.86801 | -1.6178E-03 | 2.5925E-03 | -1.6205E-03 | 9.0545E-04 | 0 | 0 |
| 3 | 16.471 | -2.4691E-02 | 7.2677E-04 | 4.6834E-03 | -2.1671E-03 | 6.5808E-04 | 0 |
| 4 | -19.829 | 4.0184E-02 | 2.0455E-02 | -6.9494E-02 | 4.3068E-02 | -1.0367E-02 | 0 |
| 5 | 9.7295 | 1.6805E-01 | -1.3407E-01 | 3.7576E-04 | -1.0017E-02 | 0 | 0 |
| 6 | 31.884 | -2.0056E-01 | 1.8606E-01 | -2.0516E-01 | 9.987E-02 | 0 | 0 |
| 8 | -6.2878 | -9.5333E-03 | -5.07E-03 | -1.6515E-02 | 4.2845E-03 | 0 | 0 |
| 9 | -0.41998 | 8.8047E-02 | -1.2879E-01 | 1.3813E-01 | -7.1978E-02 | 1.456E-02 | 0 |
| 10 | -3.1155 | 6.0043E-02 | -1.3176E-01 | 1.3817E-01 | -7.168E-02 | 1.4989E-02 | 0 |
| 11 | -87.056 | 1.1899E-01 | -1.5316E-02 | -7.8675E-03 | 2.0965E-03 | 1.3767E-04 | -5.0075E-05 |
| 12 | -6.654 | -2.8162E-02 | 1.0667E-02 | -2.463E-03 | 3.3846E-04 | -1.938E-05 | -4.4909E-07 |
| 13 | -0.6724 | -7.1865E-02 | 1.5406E-02 | -2.7094E-03 | 2.728E-04 | -8.1268E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.56 | mm | 0.0285 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.49 | mm | 0.0599 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.42 | mm | 0.155 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.63 | mm | 0.013 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.88 | mm | 0.015 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.9 | mm | 0.0872 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 3, 4, 5,
  8, 9, 10, 11 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
