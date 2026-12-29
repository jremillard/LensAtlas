# Camera lens, 6 elements, 5.73 mm

- lens: US9176305B2/example-9
- source: US9176305B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.73
- f_number: 1.8
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 5.73 mm.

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
- Half field: 23.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4937 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.6799 | 1.75 | air |  |
| 3 | 5.1194 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -16.9897 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -4.39 | 0.8 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 5.2986 | 0.5 | air | asphere |
| 8 | 40.0009 | 2.95 | 1.5168 / 64.2 | element 4 |
| 9 | -5.1357 | 0.15 | air |  |
| 10 | 3.9859 | 2.85 | 1.51104 / 56.8 | element 5, asphere |
| 11 | -8.1683 | 1 | air | asphere |
| 12 | -8.5372 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.1295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.1977942E-02 | -6.527527E-02 | 8.7612198E-02 | -5.9062691E-02 | 2.0919606E-02 | -3.0847678E-03 |
| 7 | -1 | 6.6446013E-03 | -1.4772937E-02 | 7.7478052E-03 | 2.5016146E-03 | -2.3235149E-03 | 4.3142087E-04 |
| 10 | -1 | -8.24177E-04 | -2.2395355E-04 | -8.0206578E-04 | 6.5319208E-04 | -1.9993176E-04 | 2.3038316E-05 |
| 11 | -1 | 2.6899183E-03 | -6.7725995E-03 | 4.4443686E-03 | -1.7749675E-03 | 3.5968411E-04 | -2.5737104E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.73 | mm | 0.0229 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.67 | mm | 0.0694 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.79 | mm | 0.0303 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.01 | mm | 0.0721 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.69 | mm | 0.0455 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.39 | mm | 0.0991 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
