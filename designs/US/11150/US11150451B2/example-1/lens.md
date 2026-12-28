# Zoom lens, 13 elements, 51.5 to 242.5 mm, f/4.49 to 6.35

- lens: US11150451B2/example-1
- source: US11150451B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5 to 242.5
- f_number: 4.49 to 6.35
- half_field_deg: 16 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 13 elements and one aspheric surface. The focal
length is 51.5 to 242.5 mm at f/4.49 to 6.35, with a half field of 16 to 3.4 degrees. The table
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

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 4.49 | 16 | 2.5 | 28.894 | 21.267 | 19.64181 |
| 2 | 146.99 | 5.35 | 5.5 | 30.824 | 10.857 | 10.703 | 42.682647 |
| 3 | 242.5 | 6.35 | 3.4 | 37.428 | 1.75 | 2.182 | 69.910782 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.6594 | 3.856 | 1.5168 / 63.9 | element 1 |
| 2 | 154.73019 | 0.15 | air |  |
| 3 | 60.57662 | 2 | 1.8919 / 37.1 | element 2 |
| 4 | 35.51015 | 7.425 | 1.49782 / 82.6 | element 3 |
| 5 | -265.34719 | d5 | air |  |
| 6 | 101.41493 | 1.5 | 1.49782 / 82.6 | element 4 |
| 7 | 42.78933 | 2.88 | air |  |
| 8 | -95.81122 | 1.5 | 1.755 / 52.3 | element 5 |
| 9 | 95.81122 | 2.6 | air |  |
| 10 | -57.21453 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 45.10341 | 3.196 | 1.80809 / 22.7 | element 7 |
| 12 | -332.69479 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 25.99484 | 3.973 | 1.59201 / 67 | element 8, asphere |
| 15 | infinity | 14.392 | air |  |
| 16 | 125.51396 | 1.5 | 2.00069 / 25.5 | element 9 |
| 17 | 23.07932 | 3.872 | 1.49782 / 82.6 | element 10 |
| 18 | -67.48646 | 2.834 | air |  |
| 19 | 98.90402 | 2.608 | 1.80194 / 26.4 | element 11 |
| 20 | -98.90402 | d20 | air |  |
| 21 | -66.56598 | 2.765 | 1.85895 / 22.7 | element 12 |
| 22 | -32.4798 | 4.143 | air |  |
| 23 | -26.59956 | 1.5 | 1.7725 / 49.6 | element 13 |
| 24 | 105.53899 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -8.52477E-06 | -4.03131E-09 | 1.30869E-11 | -1.23416E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.642 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.0 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 146.99 | mm | 0.588 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.682 | mm | 0.171 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.5 deg, position 2 | 14.75 | mm | 0.295 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 242.5 | mm | 0.97 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.906 | mm | 0.28 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.4 deg, position 3 | 14.75 | mm | 0.295 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
