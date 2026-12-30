# Wide-angle lens, 6 elements, 2.62 mm, f/2.18

- lens: US9602731B2/embodiment-4
- source: US9602731B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.62
- f_number: 2.18
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens assembly,
image capturing device and vehicle photographing terminal". It has 6 elements and 12 aspheric
surfaces. The focal length is 2.62 mm at f/2.18, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.926 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.947 | 1.14 | air | asphere |
| 3 | -6.517 | 1.093 | 1.583 / 30.2 | element 2, asphere |
| 4 | -8.796 | 0.543 | air | asphere |
| 5 | infinity | -0.121 | air | stop |
| 6 | 16.02 | 0.847 | 1.514 / 56.8 | element 3, asphere |
| 7 | -4.852 | 0.181 | air | asphere |
| 8 | 1.804 | 1.633 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.794 | 0.1 | air | asphere |
| 10 | -1.66 | 0.577 | 1.639 / 23.5 | element 5, asphere |
| 11 | 12.719 | 0.994 | air | asphere |
| 12 | 4.729 | 0.5 | 1.535 / 55.7 | element 6, asphere |
| 13 | 4.092 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 31.781 | -2.6871E-03 | 9.0291E-04 | -6.8419E-05 | 2.4278E-06 | 0 | 0 |
| 2 | -0.55346 | 5.6973E-03 | 5.9238E-03 | -2.318E-03 | 1.0503E-03 | 0 | 0 |
| 3 | 15.086 | -1.5772E-02 | -5.3223E-03 | -1.075E-04 | 1.2261E-03 | 2.2388E-05 | 0 |
| 4 | 35.181 | 6.5484E-02 | -1.9592E-02 | 1.5949E-04 | 5.0469E-03 | -6.6122E-04 | 0 |
| 6 | -13.375 | 1.1936E-01 | -5.6605E-02 | 1.885E-02 | -2.1113E-03 | 0 | 0 |
| 7 | -8.529 | -3.483E-02 | 2.503E-02 | -1.5544E-02 | 5.0606E-03 | 0 | 0 |
| 8 | -5.2701 | 3.8909E-02 | -2.0929E-02 | 5.681E-03 | -2.1688E-03 | 0 | 0 |
| 9 | -1.0016 | 3.9892E-02 | 1.8879E-03 | -1.4842E-02 | 5.8922E-03 | -7.1252E-04 | 5.8597E-06 |
| 10 | -2.9048 | 2.1157E-02 | 6.0705E-03 | -2.0013E-02 | 1.0509E-02 | -1.6234E-03 | 0 |
| 11 | 52.777 | 6.6896E-02 | -1.1638E-02 | 1.711E-03 | -5.1379E-04 | -2.8731E-05 | 0 |
| 12 | -3.0592 | -9.0033E-03 | -2.975E-03 | 9.8032E-04 | -1.0397E-04 | 4.2592E-06 | 0 |
| 13 | -0.32861 | -1.0548E-02 | -4.7423E-03 | 1.5248E-03 | -2.5153E-04 | 2.2032E-05 | -8.6733E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.62 | mm | 0.0105 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.09 | mm | 0.0327 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -52.38 | mm | 0.419 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.35 | mm | 0.0588 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.26 | mm | 0.0181 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -78.16 | mm | 0.625 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14 of surfaces 10, 13 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
