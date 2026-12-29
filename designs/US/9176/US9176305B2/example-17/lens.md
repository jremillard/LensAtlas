# Camera lens, 6 elements, 4.21 mm

- lens: US9176305B2/example-17
- source: US9176305B2
- example: Example 17, TABLE-US-00017 in text.md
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.1081 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.2171 | 1.5 | air |  |
| 3 | 16.2238 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -28.5694 | 0.95 | air |  |
| 5 | -20.9426 | 0.8 | 1.61396 / 25.5 | element 3, asphere |
| 6 | 5.4512 | 0.25 | air | asphere |
| 7 | infinity | 0.25 | air | stop |
| 8 | 28.8034 | 2.9 | 1.58313 / 59.4 | element 4 |
| 9 | -3.8918 | 0.15 | air |  |
| 10 | 4.5559 | 3 | 1.53389 / 56 | element 5, asphere |
| 11 | -6.6767 | 1 | air | asphere |
| 12 | -4.9723 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.0784 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 5 | -1 | 3.0669869E-02 | -8.8938432E-02 | 9.2339788E-02 | -5.8744845E-02 | 1.9886508E-02 | -2.8094543E-03 |
| 6 | -1 | 5.0822352E-03 | -1.8931229E-02 | 5.8451331E-03 | 2.3804051E-03 | -1.8823789E-03 | 3.7914861E-04 |
| 10 | -1 | -1.253004E-03 | 2.5128402E-03 | -1.3777984E-03 | 6.827877E-04 | -1.663124E-04 | 2.072731E-05 |
| 11 | -1 | 7.9354727E-03 | -8.43177E-03 | 4.9406498E-03 | -1.7127414E-03 | 3.4495859E-04 | -2.6376292E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00017 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.38 | mm | 0.067 | printed | TABLE-US-00017 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.03 | mm | 0.0962 | printed | TABLE-US-00017 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.96 | mm | 0.0557 | printed | TABLE-US-00017 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.08 | mm | 0.0486 | printed | TABLE-US-00017 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.59 | mm | 0.0447 | printed | TABLE-US-00017 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.35 | mm | 0.0508 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
