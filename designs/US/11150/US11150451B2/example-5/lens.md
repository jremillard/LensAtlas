# Zoom lens, 14 elements, 51.5 to 242.48 mm, f/4.49 to 6.35

- lens: US11150451B2/example-5
- source: US11150451B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5 to 242.48
- f_number: 4.49 to 6.35
- half_field_deg: 16.1 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 14 elements and one aspheric surface. The focal
length is 51.5 to 242.48 mm at f/4.49 to 6.35, with a half field of 16.1 to 3.4 degrees. The table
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

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 4.49 | 16.1 | 1.2 | 29.679 | 20.216 | 5.973 | 12.228453 |
| 2 | 146.99 | 5.22 | 5.5 | 32.757 | 9.845 | 10.855 | 23.393 | 12.168203 |
| 3 | 242.48 | 6.35 | 3.4 | 39.155 | 1.514 | 1.386 | 50.613 | 12.238068 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.18642 | 3.866 | 1.62299 / 58.1 | element 1 |
| 2 | 106.62157 | 0.15 | air |  |
| 3 | 59.10574 | 2 | 1.90275 / 36.3 | element 2 |
| 4 | 36.52221 | 7.578 | 1.49782 / 82.6 | element 3 |
| 5 | -659.38914 | d5 | air |  |
| 6 | 29.79653 | 1.5 | 1.72916 / 54.6 | element 4 |
| 7 | 25.16699 | 7.18 | air |  |
| 8 | -88.47901 | 1.5 | 1.816 / 46.6 | element 5 |
| 9 | 55.88999 | 1.662 | air |  |
| 10 | -43.8691 | 1.5 | 1.6516 / 58.6 | element 6 |
| 11 | 68.86771 | 2.985 | 1.80809 / 22.7 | element 7 |
| 12 | -109.96417 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 25.79838 | 3.809 | 1.59201 / 67 | element 8, asphere |
| 15 | -279.37355 | 17.406 | air |  |
| 16 | -247.49695 | 1.5 | 2.00069 / 25.5 | element 9 |
| 17 | 21.0107 | 3.365 | 1.49782 / 82.6 | element 10 |
| 18 | -72.37303 | 2.817 | air |  |
| 19 | 51.6462 | 3.167 | 1.79504 / 28.7 | element 11 |
| 20 | -54.87648 | d20 | air |  |
| 21 | -383.32468 | 3.902 | 1.73537 / 27.7 | element 12 |
| 22 | -22.63165 | 0.334 | air |  |
| 23 | -22.44228 | 1.5 | 1.816 / 46.6 | element 13 |
| 24 | 52.43184 | d24 | air |  |
| 25 | -66.76465 | 1.5 | 1.5168 / 63.9 | element 14 |
| 26 | -190.01529 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -7.8675E-06 | -2.82414E-09 | -5.58002E-12 | -5.40323E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.228 | mm | 0.0489 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.1 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 146.99 | mm | 0.588 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.167 | mm | 0.0735 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.5 deg, position 2 | 14.75 | mm | 0.295 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 242.48 | mm | 0.97 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.232 | mm | 0.121 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.4 deg, position 3 | 14.75 | mm | 0.295 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
