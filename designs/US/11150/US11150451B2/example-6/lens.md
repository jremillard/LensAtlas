# Zoom lens, 13 elements, 51.5 to 242.5 mm, f/4.49 to 6.35

- lens: US11150451B2/example-6
- source: US11150451B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5 to 242.5
- f_number: 4.49 to 6.35
- half_field_deg: 16.5 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 13 elements and one aspheric surface. The focal
length is 51.5 to 242.5 mm at f/4.49 to 6.35, with a half field of 16.5 to 3.4 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d18 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 4.49 | 16.5 | 6.64 | 42.959 | 14.018 | 5.885 | 16.058259 |
| 2 | 147 | 5.12 | 5.6 | 45.984 | 11.661 | 10.921 | 16.936 | 16.035095 |
| 3 | 242.5 | 6.35 | 3.4 | 55 | 2.493 | 2.595 | 41.414 | 16.083038 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.23242 | 3.136 | 1.48749 / 70.3 | element 1 |
| 2 | 128.12637 | 0.15 | air |  |
| 3 | 70.00768 | 2 | 1.8919 / 37.1 | element 2 |
| 4 | 44.09599 | 6.484 | 1.49782 / 82.6 | element 3 |
| 5 | -346.69704 | d5 | air |  |
| 6 | -144.15859 | 1.5 | 1.618 / 63.3 | element 4 |
| 7 | 69.26357 | 1.742 | air |  |
| 8 | -59.86879 | 1.5 | 1.618 / 63.3 | element 5 |
| 9 | 39.22 | 2.89 | 1.80809 / 22.8 | element 6 |
| 10 | 116.35585 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 22.82058 | 4.27 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -352.54253 | 9.345 | air |  |
| 14 | 341.42758 | 1.5 | 1.95375 / 32.3 | element 8 |
| 15 | 17.61559 | 3.948 | 1.49782 / 82.6 | element 9 |
| 16 | -89.90153 | 9.738 | air |  |
| 17 | 40.00424 | 3.341 | 1.62004 / 36.4 | element 10 |
| 18 | -124.57218 | d18 | air |  |
| 19 | -48.94477 | 2.849 | 1.64769 / 33.7 | element 11 |
| 20 | -25.84032 | 4.651 | air |  |
| 21 | -21.3256 | 1.5 | 1.618 / 63.3 | element 12 |
| 22 | 65.03472 | d22 | air |  |
| 23 | -102.08397 | 2.443 | 1.48749 / 70.3 | element 13 |
| 24 | -69.00838 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -7.37913E-06 | -5.05231E-09 | -5.01437E-11 | 1.59136E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.057 | mm | 0.0642 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.5 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 147 | mm | 0.588 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.033 | mm | 0.0735 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 242.5 | mm | 0.97 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.082 | mm | 0.121 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
