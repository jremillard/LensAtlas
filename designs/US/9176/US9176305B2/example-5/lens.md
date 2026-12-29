# Camera lens, 6 elements, 4.22 mm

- lens: US9176305B2/example-5
- source: US9176305B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 1.8
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 4.22 mm.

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
| 1 | 15.7973 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.3248 | 1.75 | air |  |
| 3 | 15.2662 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -16.9241 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -13.0377 | 0.8 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 5.9356 | 0.5 | air | asphere |
| 8 | 19.9685 | 2.95 | 1.6228 / 57.1 | element 4 |
| 9 | -4.0314 | 0.15 | air |  |
| 10 | 5.2421 | 2.85 | 1.53389 / 56 | element 5, asphere |
| 11 | -6.5727 | 1 | air | asphere |
| 12 | -4.6926 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.1273 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.2874648E-02 | -7.3248552E-02 | 8.6304819E-02 | -5.8843144E-02 | 2.105482E-02 | -3.226641E-03 |
| 7 | -1 | 7.9727556E-03 | -1.6085553E-02 | 7.0973534E-03 | 2.3062129E-03 | -2.322586E-03 | 4.3811914E-04 |
| 10 | -1 | 4.5807027E-04 | 7.2087549E-04 | -7.2020212E-04 | 6.7362066E-04 | -1.9345653E-04 | 2.4661294E-05 |
| 11 | -1 | 4.4312281E-03 | -6.6536695E-03 | 4.5971058E-03 | -1.7428058E-03 | 3.6191954E-04 | -2.6573008E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.54 | mm | 0.0603 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.43 | mm | 0.0754 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.54 | mm | 0.0523 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.65 | mm | 0.0452 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.96 | mm | 0.0477 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.94 | mm | 0.0475 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
