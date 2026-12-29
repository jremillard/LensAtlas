# Camera lens, 6 elements, 4.51 mm

- lens: US9176305B2/example-4
- source: US9176305B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.51
- f_number: 1.5
- half_field_deg: 28.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 4.51 mm.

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
- Half field: 28.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.0009 | 2 | 1.58913 / 61.1 | element 1 |
| 2 | 3.0802 | 1.3501 | air |  |
| 3 | 10.3557 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -21.1175 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -10.0005 | 0.8 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 8.485 | 0.5 | air | asphere |
| 8 | 15 | 2.9 | 1.58313 / 59.4 | element 4 |
| 9 | -3.9107 | 0.15 | air |  |
| 10 | 5.9838 | 2.85 | 1.53389 / 56 | element 5, asphere |
| 11 | -8.9971 | 1 | air | asphere |
| 12 | -6.428 | 0.8 | 1.92286 / 18.9 | element 6 |
| 13 | -69.4406 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.3041 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 6 | -1 | 3.5228903E-02 | -5.0649592E-02 | 3.3223498E-02 | -1.0945215E-02 | 1.5611772E-03 | -1.0983154E-04 |
| 7 | -1 | 1.9223681E-02 | -1.8824806E-02 | 7.4831328E-03 | 1.2645651E-03 | -1.2159414E-03 | 1.6730126E-04 |
| 10 | -1 | -4.769972E-03 | 4.9818854E-03 | -2.3953677E-03 | 2.6571937E-04 | 7.941571E-05 | -1.5614975E-05 |
| 11 | -1 | 3.7138444E-03 | -3.1439772E-03 | 5.8452577E-04 | -3.3455683E-04 | 1.0830034E-04 | -9.0017241E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.51 | mm | 0.018 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.46 | mm | 0.0517 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.17 | mm | 0.0654 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.36 | mm | 0.0589 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.64 | mm | 0.0451 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.21 | mm | 0.0577 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.72 | mm | 0.0618 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
