# Camera lens, 6 elements, 5.92 mm

- lens: US9176305B2/example-10
- source: US9176305B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.92
- f_number: 1.8
- half_field_deg: 22.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 5.92 mm.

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
- Half field: 22.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4996 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.4377 | 1.25 | air |  |
| 3 | 5.0346 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -16.9963 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -4.608 | 0.8 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 5.8008 | 0.6065 | air | asphere |
| 8 | 40.0008 | 2.9942 | 1.5168 / 64.2 | element 4 |
| 9 | -4.834 | 0.15 | air |  |
| 10 | 4.2287 | 2.85 | 1.51104 / 56.8 | element 5, asphere |
| 11 | -9.6733 | 1 | air | asphere |
| 12 | -8.8279 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.3046 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 6 | -1 | 1.7733519E-02 | -5.2670746E-02 | 7.9655386E-02 | -5.8352795E-02 | 2.2247577E-02 | -3.5007665E-03 |
| 7 | -1 | 7.5392427E-03 | -1.3106044E-02 | 8.3201966E-03 | 2.1817568E-03 | -2.6873985E-03 | 5.7372027E-04 |
| 10 | -1 | 3.0993907E-04 | -1.5783426E-04 | -9.0967502E-04 | 6.5041123E-04 | -1.983688E-04 | 2.4481605E-05 |
| 11 | -1 | 3.5660578E-03 | -6.6485783E-03 | 4.0325694E-03 | -1.7658254E-03 | 3.8667791E-04 | -2.8103141E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.92 | mm | 0.0237 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.92 | mm | 0.0634 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.65 | mm | 0.0372 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.06 | mm | 0.0325 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.54 | mm | 0.0683 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.19 | mm | 0.0495 | printed | TABLE-US-00010 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.96 | mm | 0.104 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
