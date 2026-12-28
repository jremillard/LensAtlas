# Miniature camera lens, 4 elements, 1.79 mm, f/2.2

- lens: US8878975B2/embodiment-8
- source: US8878975B2
- example: Embodiment 8, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.79
- f_number: 2.2
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image optical lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.79 mm at f/2.2, with a half field
of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.092 | air | stop |
| 2 | 0.77086 | 0.375 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.63691 | 0.121 | air | asphere |
| 4 | -57.1429 | 0.229 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.91941 | 0.095 | air | asphere |
| 6 | -3.3714 | 0.408 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.43419 | 0.03 | air | asphere |
| 8 | -5.177 | 0.308 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.51797 | 0.3 | air | asphere |
| 10 | infinity | 0.15 | 1.517 / 64.2 |  |
| 11 | infinity | 0.249 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.590207 | 1.29944E-01 | -9.0202E-01 | 8.45259E+00 | -4.07801E+01 | 0 | 0 | 0 |
| 3 | 0.950844 | -8.97079E-01 | -2.40064E+00 | -1.16892E+01 | 2.71627E+01 | 0 | 0 | 0 |
| 4 | 1 | -1.94216E+00 | -1.89219E+00 | -4.45207E+01 | 3.90039E+02 | -7.03478E+02 | 0 | 0 |
| 5 | -43.7226 | -3.6254E-01 | -1.30995E+00 | -5.04117E+00 | 5.54399E+01 | 0 | 0 | 0 |
| 6 | 0 | 7.95369E-01 | -1.12124E+00 | 2.73425E+01 | -3.44447E+02 | 1.68048E+03 | -3.91685E+03 | 3.60094E+03 |
| 7 | -3.78741 | -4.71098E-01 | 2.66936E+00 | 1.27815E+01 | -4.67151E+01 | -2.06214E+01 | 2.00188E+02 | -1.80526E+02 |
| 8 | -4.63064 | -7.43753E-01 | 2.38508E+00 | -4.84594E+00 | 6.51141E+00 | -5.70721E+00 | 5.79936E+00 | -4.08736E+00 |
| 9 | -7.27453 | -8.63879E-01 | 2.63994E+00 | -6.44965E+00 | 1.0286E+01 | -1.01112E+01 | 5.46982E+00 | -1.22588E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.79 | mm | 0.00716 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.37 | mm | 0.035 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.87 | mm | 0.00696 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.85 | mm | 0.0068 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
