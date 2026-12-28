# Zoom lens, 14 elements, 51.5 to 242.51 mm, f/4.49 to 6.35

- lens: US11150451B2/example-2
- source: US11150451B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5 to 242.51
- f_number: 4.49 to 6.35
- half_field_deg: 16 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 14 elements and one aspheric surface. The focal
length is 51.5 to 242.51 mm at f/4.49 to 6.35, with a half field of 16 to 3.4 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 4.49 | 16 | 2.003 | 26.003 | 21.26 | 19.520722 |
| 2 | 147 | 5.33 | 5.5 | 30.544 | 9.906 | 10.791 | 41.599481 |
| 3 | 242.51 | 6.35 | 3.4 | 36.912 | 1.75 | 2.282 | 68.628891 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.13584 | 4.009 | 1.5168 / 63.9 | element 1 |
| 2 | 169.41882 | 0.15 | air |  |
| 3 | 58.78287 | 2 | 1.90004 / 36.3 | element 2 |
| 4 | 35.74722 | 7.264 | 1.49782 / 82.6 | element 3 |
| 5 | -369.04726 | d5 | air |  |
| 6 | 129.61183 | 1.5 | 1.48749 / 70.3 | element 4 |
| 7 | 44.54195 | 5.235 | air |  |
| 8 | -87.39254 | 1.5 | 1.82128 / 39.3 | element 5 |
| 9 | 72.6304 | 2.572 | air |  |
| 10 | -48.97929 | 1.5 | 1.755 / 52.3 | element 6 |
| 11 | 47.83568 | 3.376 | 1.80809 / 22.7 | element 7 |
| 12 | -113.72334 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 28 | 3.189 | 1.59201 / 67 | element 8, asphere |
| 15 | 83.02809 | 0.15 | air |  |
| 16 | 36.24963 | 3.196 | 1.49289 / 69.9 | element 9 |
| 17 | 264.57441 | 12.166 | air |  |
| 18 | 232.65896 | 1.5 | 2.001 / 29.1 | element 10 |
| 19 | 21.43772 | 3.929 | 1.49782 / 82.6 | element 11 |
| 20 | -55.47598 | 2.145 | air |  |
| 21 | 75.79063 | 2.613 | 1.83238 / 31.6 | element 12 |
| 22 | -129.42011 | d22 | air |  |
| 23 | -64.66082 | 2.812 | 1.80809 / 22.7 | element 13 |
| 24 | -30.79887 | 3.516 | air |  |
| 25 | -26.32863 | 1.5 | 1.76127 / 51.3 | element 14 |
| 26 | 100 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -7.36136E-06 | -2.03409E-09 | 1.41855E-11 | -1.07528E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.521 | mm | 0.0781 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.0 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 147 | mm | 0.588 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.599 | mm | 0.166 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.5 deg, position 2 | 14.75 | mm | 0.295 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 242.51 | mm | 0.97 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.637 | mm | 0.275 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.4 deg, position 3 | 14.75 | mm | 0.295 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
