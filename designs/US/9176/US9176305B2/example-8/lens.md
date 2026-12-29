# Camera lens, 6 elements, 4.14 mm

- lens: US9176305B2/example-8
- source: US9176305B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.14
- f_number: 1.8
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 4.14 mm.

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
- Half field: 30.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4886 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.3535 | 1.75 | air |  |
| 3 | 15.9048 | 2.5 | 1.7725 / 49.6 | element 2 |
| 4 | -16.7861 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -13.1461 | 0.8 | 1.58362 / 30.2 | element 3, asphere |
| 7 | 6.33 | 0.5 | air | asphere |
| 8 | 19.9125 | 2.95 | 1.58913 / 61.1 | element 4 |
| 9 | -3.9576 | 0.15 | air |  |
| 10 | 4.9183 | 2.85 | 1.5338 / 56 | element 5, asphere |
| 11 | -6.4421 | 1 | air | asphere |
| 12 | -4.4626 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.1295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.8705887E-02 | -8.2653803E-02 | 9.2590165E-02 | -5.9247453E-02 | 1.9778276E-02 | -2.9205973E-03 |
| 7 | -1 | 7.5907E-03 | -1.4064467E-02 | 6.2793869E-03 | 2.2349364E-03 | -2.2440534E-03 | 4.2507606E-04 |
| 10 | -1 | 4.3767109E-04 | 5.2163893E-04 | -3.7193457E-04 | 6.4924571E-04 | -2.0900936E-04 | 2.8735876E-05 |
| 11 | -1 | 4.2535131E-03 | -5.7388776E-03 | 4.4347984E-03 | -1.7204544E-03 | 3.7825889E-04 | -3.189463E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.14 | mm | 0.0166 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.68 | mm | 0.0614 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.94 | mm | 0.0875 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.21 | mm | 0.0577 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.87 | mm | 0.047 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.72 | mm | 0.0458 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.6 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
