# Camera lens, 6 elements, 4.2 mm

- lens: US9176305B2/example-18
- source: US9176305B2
- example: Example 18, TABLE-US-00018 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 1.8
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 4.2 mm.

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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.7886 | 1.75 | 1.755 / 52.3 | element 1 |
| 2 | 3.5538 | 1.5 | air |  |
| 3 | 9.0635 | 2.5 | 1.83481 / 42.7 | element 2 |
| 4 | -13.5645 | 0.95 | air |  |
| 5 | 77.8236 | 0.8 | 1.63355 / 23.6 | element 3, asphere |
| 6 | 4.656 | 0.25 | air | asphere |
| 7 | infinity | 0.25 | air | stop |
| 8 | -124.6886 | 2.9 | 1.58313 / 59.4 | element 4 |
| 9 | -4.6122 | 0.15 | air |  |
| 10 | 4.2172 | 3 | 1.53389 / 56 | element 5, asphere |
| 11 | -5.6427 | 1 | air | asphere |
| 12 | -4.7018 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.0771 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 5 | -1 | 2.5869581E-02 | -8.3884335E-02 | 8.9865171E-02 | -5.8785515E-02 | 2.0355547E-02 | -2.8255948E-03 |
| 6 | -1 | 1.2510596E-03 | -1.9658086E-02 | 5.0704022E-03 | 2.2390423E-03 | -1.7745286E-03 | 4.1570054E-04 |
| 10 | -1 | -1.2384623E-03 | 2.5659755E-03 | -1.3416888E-03 | 6.9608287E-04 | -1.6535504E-04 | 2.0081774E-05 |
| 11 | -1 | 9.4807217E-03 | -8.4663952E-03 | 5.0457963E-03 | -1.6745566E-03 | 3.4808366E-04 | -3.0696592E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.65 | mm | 0.0452 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.85 | mm | 0.0548 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.85 | mm | 0.0628 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.14 | mm | 0.0651 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.06 | mm | 0.0405 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.95 | mm | 0.0476 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
