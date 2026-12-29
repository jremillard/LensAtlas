# Camera lens, 6 elements, 4.21 mm

- lens: US9176305B2/example-19
- source: US9176305B2
- example: Example 19, TABLE-US-00019 in text.md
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
| 1 | 19.8779 | 1.75 | 1.713 / 53.9 | element 1 |
| 2 | 3.3964 | 1.5 | air |  |
| 3 | 9.4875 | 2.5 | 1.755 / 52.3 | element 2 |
| 4 | -19.1241 | 0.95 | air |  |
| 5 | 33.9076 | 0.8 | 1.61396 / 25.5 | element 3, asphere |
| 6 | 4.813 | 0.25 | air | asphere |
| 7 | infinity | 0.25 | air | stop |
| 8 | 76.0495 | 2.9 | 1.58313 / 59.4 | element 4 |
| 9 | -4.2338 | 0.15 | air |  |
| 10 | 4.4704 | 3 | 1.53389 / 56 | element 5, asphere |
| 11 | -6.5586 | 1 | air | asphere |
| 12 | -4.5889 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.078 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 5 | -1 | 3.1393128E-02 | -8.6960673E-02 | 9.1434536E-02 | -5.9009652E-02 | 1.9953415E-02 | -2.7353426E-03 |
| 6 | -1 | 6.519193E-03 | -1.9952509E-02 | 5.2779971E-03 | 2.185822E-03 | -1.8920639E-03 | 4.1913551E-04 |
| 10 | -1 | -1.3732364E-03 | 2.8895238E-03 | -1.3324877E-03 | 6.8770942E-04 | -1.6582422E-04 | 2.0886941E-05 |
| 11 | -1 | 8.3254704E-03 | -8.4463389E-03 | 4.9965045E-03 | -1.6934405E-03 | 3.4607803E-04 | -2.8861121E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.01 | mm | 0.0481 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.73 | mm | 0.0698 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.23 | mm | 0.0738 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.97 | mm | 0.0558 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.5 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.79 | mm | 0.0463 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
