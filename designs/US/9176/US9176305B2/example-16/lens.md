# Camera lens, 6 elements, 5.11 mm

- lens: US9176305B2/example-16
- source: US9176305B2
- example: Example 16, TABLE-US-00016 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.11
- f_number: 1.8
- half_field_deg: 25.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 5.11 mm.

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
- Half field: 25.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.0102 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 4.904 | 1.2501 | air |  |
| 3 | 6.9855 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -10.526 | 1.1001 | air |  |
| 5 | -5.4099 | 0.8 | 1.61396 / 25.5 | element 3, asphere |
| 6 | 8.1243 | 0.25 | air | asphere |
| 7 | infinity | 0.25 | air | stop |
| 8 | 72.2471 | 2.95 | 1.62041 / 60.3 | element 4 |
| 9 | -4.6069 | 0.15 | air |  |
| 10 | 5.3928 | 2.8506 | 1.53389 / 56 | element 5, asphere |
| 11 | -12.401 | 1 | air | asphere |
| 12 | -8.0297 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.3056 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 5 | -1 | 1.2588476E-02 | -5.9309926E-02 | 7.8712342E-02 | -5.7590302E-02 | 2.1358796E-02 | -3.1128204E-03 |
| 6 | -1 | -2.6965044E-03 | -6.624122E-03 | 2.8755124E-03 | 1.4787029E-03 | -1.4086614E-03 | 3.5269203E-04 |
| 10 | -1 | -7.4948547E-04 | 8.2458115E-04 | -7.9531934E-04 | 6.0536347E-04 | -2.1019359E-04 | 3.38369E-05 |
| 11 | -1 | 3.8701776E-03 | -5.1881882E-03 | 3.7066104E-03 | -1.7491324E-03 | 4.1797856E-04 | -2.8406092E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.11 | mm | 0.0204 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.58 | mm | 0.0526 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.1 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.17 | mm | 0.0414 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.08 | mm | 0.0566 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.45 | mm | 0.0596 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.43 | mm | 0.0914 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
