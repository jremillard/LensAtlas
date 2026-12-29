# Camera lens, 6 elements, 4.39 mm

- lens: US9176305B2/example-7
- source: US9176305B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: 1.8
- half_field_deg: 29.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 4.39 mm.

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
- Half field: 29.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4696 | 1.75 | 1.755 / 52.3 | element 1 |
| 2 | 3.4794 | 1.75 | air |  |
| 3 | 8.6639 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -16.9646 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -13.0471 | 0.8 | 1.63355 / 23.6 | element 3, asphere |
| 7 | 6.0265 | 0.5 | air | asphere |
| 8 | 40.0006 | 2.95 | 1.58313 / 59.4 | element 4 |
| 9 | -4.089 | 0.15 | air |  |
| 10 | 4.7573 | 2.85 | 1.53389 / 56 | element 5, asphere |
| 11 | -6.758 | 1 | air | asphere |
| 12 | -4.8327 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.1235 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.3142812E-02 | -7.0776465E-02 | 8.6542616E-02 | -5.9087402E-02 | 2.0950626E-02 | -3.0994875E-03 |
| 7 | -1 | 9.504705E-03 | -1.6268456E-02 | 7.0260769E-03 | 2.3372241E-03 | -2.3049871E-03 | 4.2815738E-04 |
| 10 | -1 | 5.144664E-04 | 8.0159611E-04 | -6.6634317E-04 | 6.6318695E-04 | -1.9777407E-04 | 2.5499511E-05 |
| 11 | -1 | 4.2379048E-03 | -6.569414E-03 | 4.5466236E-03 | -1.7419005E-03 | 3.6491526E-04 | -2.7430523E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.34 | mm | 0.0507 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.81 | mm | 0.0545 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.4 | mm | 0.0512 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.52 | mm | 0.0522 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.72 | mm | 0.0458 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.14 | mm | 0.0491 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
