# Zoom lens, 12 elements, 51.5 to 242.5 mm, f/4.49 to 6.35

- lens: US11150451B2/example-8
- source: US11150451B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 12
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
for manufacturing the zoom optical system". It has 12 elements and one aspheric surface. The focal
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d16 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 4.49 | 16.5 | 3.189 | 52.75 | 12.22 | 5.964 | 15.98855 |
| 2 | 147 | 5.23 | 5.6 | 50.971 | 16.964 | 8.654 | 18.848 | 16.006805 |
| 3 | 242.5 | 6.35 | 3.4 | 61.368 | 2.613 | 2.561 | 40.545 | 16.055481 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.20579 | 2 | 1.8919 / 37.1 | element 1 |
| 2 | 46.51466 | 9.965 | 1.49782 / 82.6 | element 2 |
| 3 | -253.04363 | d3 | air |  |
| 4 | -113.59911 | 1.5 | 1.618 / 63.3 | element 3 |
| 5 | 96.53848 | 1.543 | air |  |
| 6 | -75.73354 | 1.5 | 1.58913 / 61.2 | element 4 |
| 7 | 42.43845 | 2.891 | 1.84666 / 23.8 | element 5 |
| 8 | 109.64148 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 23.81391 | 4.594 | 1.61881 / 63.9 | element 6, asphere |
| 11 | -192.35661 | 11.074 | air |  |
| 12 | -109.3216 | 1.5 | 1.95375 / 32.3 | element 7 |
| 13 | 18.85959 | 3.991 | 1.49782 / 82.6 | element 8 |
| 14 | -49.11786 | 10.482 | air |  |
| 15 | 42.16349 | 3.131 | 1.69895 / 30.1 | element 9 |
| 16 | -192.85659 | d16 | air |  |
| 17 | -58.0091 | 3.101 | 1.62004 / 36.4 | element 10 |
| 18 | -24.00528 | 3.399 | air |  |
| 19 | -20.05219 | 1.5 | 1.618 / 63.3 | element 11 |
| 20 | 56.15912 | d20 | air |  |
| 21 | -99.07327 | 3.231 | 1.48749 / 70.3 | element 12 |
| 22 | -69.36557 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -6.04393E-06 | -5.13093E-09 | -1.58013E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.987 | mm | 0.0639 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.5 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 147 | mm | 0.588 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.005 | mm | 0.0735 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 242.5 | mm | 0.97 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.052 | mm | 0.121 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
