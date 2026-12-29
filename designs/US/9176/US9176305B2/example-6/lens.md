# Camera lens, 6 elements, 4.62 mm

- lens: US9176305B2/example-6
- source: US9176305B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: 1.8
- half_field_deg: 26.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 4.62 mm.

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
- Half field: 26.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4575 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.26 | 1.75 | air |  |
| 3 | 13.6719 | 2.8 | 1.883 / 40.8 | element 2 |
| 4 | -6.8257 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -8.2278 | 0.8 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 5.8228 | 0.5 | air | asphere |
| 8 | infinity | 2.95 | 1.6228 / 57.1 | element 4 |
| 9 | -4.9433 | 0.15 | air |  |
| 10 | 5.4172 | 2.85 | 1.53389 / 56 | element 5, asphere |
| 11 | -5.4513 | 1 | air | asphere |
| 12 | -5.8223 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 2.1042 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 6 | -1 | 1.6063569E-02 | -7.4794148E-02 | 8.0971002E-02 | -5.6411428E-02 | 2.3218356E-02 | -4.0204158E-03 |
| 7 | -1 | 3.5923699E-03 | -2.9163453E-02 | 8.2294448E-03 | 4.1293627E-03 | -2.0275166E-03 | 2.1786546E-04 |
| 10 | -1 | -1.5436303E-04 | -6.5226132E-04 | -7.9417578E-04 | 6.3276256E-04 | -2.0192203E-04 | 2.8160436E-05 |
| 11 | -1 | 2.8639683E-03 | -5.4333976E-03 | 4.3861463E-03 | -1.8014827E-03 | 3.6013912E-04 | -2.3407575E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.62 | mm | 0.0185 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.41 | mm | 0.0593 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.51 | mm | 0.0441 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.44 | mm | 0.0435 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.94 | mm | 0.0635 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.66 | mm | 0.0613 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
