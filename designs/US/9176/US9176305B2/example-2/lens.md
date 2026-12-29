# Camera lens, 6 elements, 4.22 mm

- lens: US9176305B2/example-2
- source: US9176305B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 1.8
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 4.22 mm.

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
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.5249 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.0756 | 1.5 | air |  |
| 3 | 9.2843 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -19.9557 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -10.1103 | 0.8 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 5.8412 | 0.5 | air | asphere |
| 8 | 19.9542 | 2.95 | 1.58313 / 59.4 | element 4 |
| 9 | -4.1655 | 0.15 | air |  |
| 10 | 4.6898 | 2.85 | 1.53389 / 56 | element 5, asphere |
| 11 | -6.3523 | 1 | air | asphere |
| 12 | -5.1641 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.1533 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 6 | -1 | 3.3471362E-02 | -8.3673761E-02 | 9.5484335E-02 | -5.9464259E-02 | 1.9447384E-02 | -2.7262568E-03 |
| 7 | -1 | 7.5887798E-03 | -1.3390684E-02 | 6.443836E-03 | 2.1440105E-03 | -2.0973921E-03 | 3.6461745E-04 |
| 10 | -1 | -1.6311585E-03 | 2.6360238E-03 | -1.4208349E-03 | 6.8225109E-04 | -1.6402261E-04 | 2.1135077E-05 |
| 11 | -1 | 1.0977267E-02 | -1.0074125E-02 | 4.9602527E-03 | -1.6472167E-03 | 3.5843224E-04 | -3.0117905E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.63 | mm | 0.053 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.48 | mm | 0.0598 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.92 | mm | 0.0474 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.19 | mm | 0.0495 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.55 | mm | 0.0444 | printed | TABLE-US-00002 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.64 | mm | 0.0531 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
