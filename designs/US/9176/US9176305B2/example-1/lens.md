# Camera lens, 6 elements, 4.21 mm

- lens: US9176305B2/example-1
- source: US9176305B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 1.8
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 4.21 mm.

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
| 1 | 17.5325 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.054 | 1.5 | air |  |
| 3 | 8.6848 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -19.9438 | 0.25 | air |  |
| 5 | infinity | 0.73 | air | stop |
| 6 | -8.1639 | 0.8 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 5.8669 | 0.5 | air | asphere |
| 8 | 19.94 | 2.95 | 1.58313 / 59.4 | element 4 |
| 9 | -4.1511 | 0.15 | air |  |
| 10 | 4.6963 | 2.85 | 1.53389 / 56 | element 5, asphere |
| 11 | -6.2612 | 1 | air | asphere |
| 12 | -5.3917 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.2512 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 6 | -1 | 3.6733222E-02 | -8.7706429E-02 | 9.9773106E-02 | -6.0217892E-02 | 1.8644648E-02 | -2.4228506E-03 |
| 7 | -1 | 4.8761058E-03 | -9.0798427E-03 | 5.3146332E-03 | 1.9700994E-03 | -2.0058796E-03 | 3.6311408E-04 |
| 10 | -1 | -1.6150691E-03 | 2.5219772E-03 | -1.5149736E-03 | 6.9273725E-04 | -1.58581E-04 | 1.9583278E-05 |
| 11 | -1 | 1.3360789E-02 | -1.1405448E-02 | 5.00754E-03 | -1.6056141E-03 | 3.6356528E-04 | -3.2291275E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.57 | mm | 0.0526 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.14 | mm | 0.0571 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.44 | mm | 0.0435 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.17 | mm | 0.0494 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.53 | mm | 0.0442 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.99 | mm | 0.0559 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
