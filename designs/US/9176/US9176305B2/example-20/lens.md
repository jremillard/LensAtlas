# Camera lens, 6 elements, 5.91 mm

- lens: US9176305B2/example-20
- source: US9176305B2
- example: Example 20, TABLE-US-00020 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.91
- f_number: 1.8
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 5.91 mm.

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
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4939 | 1.75 | 1.7725 / 49.6 | element 1 |
| 2 | 3.6111 | 1.25 | air |  |
| 3 | 4.7139 | 2.5 | 1.834 / 37.2 | element 2 |
| 4 | -16.9989 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -6.522 | 0.8 | 1.63355 / 23.6 | element 3, asphere |
| 7 | 5.8725 | 0.5 | air | asphere |
| 8 | 40.0006 | 2.95 | 1.5168 / 64.2 | element 4 |
| 9 | -4.6242 | 0.15 | air |  |
| 10 | 4.2588 | 3.5 | 1.51104 / 56.8 | element 5, asphere |
| 11 | -16.6843 | 1 | air | asphere |
| 12 | -8.7938 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.0538 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 6 | -1 | 7.2390437E-03 | -4.6283514E-02 | 6.6392069E-02 | -5.1487038E-02 | 2.0859023E-02 | -3.3740349E-03 |
| 7 | -1 | -3.0276571E-03 | -9.3718389E-03 | 4.7778112E-03 | -6.4064575E-04 | 4.0638349E-04 | -1.0699402E-04 |
| 10 | -1 | -1.4962326E-04 | 3.4477491E-05 | -1.1486513E-03 | 7.0278537E-04 | -1.7952806E-04 | 1.6975985E-05 |
| 11 | -1 | 3.2036726E-03 | -6.3095606E-03 | 3.6878379E-03 | -1.7425956E-03 | 3.8965389E-04 | -3.0648549E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.91 | mm | 0.0236 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.51 | mm | 0.0521 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.67 | mm | 0.0374 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.76 | mm | 0.0381 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.21 | mm | 0.0657 | printed | TABLE-US-00020 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.04 | mm | 0.0563 | printed | TABLE-US-00020 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.89 | mm | 0.103 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
