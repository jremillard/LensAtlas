# Zoom lens, 13 elements, 51.5 to 242.46 mm, f/4.45 to 6.35

- lens: US11150451B2/example-7
- source: US11150451B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5 to 242.46
- f_number: 4.45 to 6.35
- half_field_deg: 16.3 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 13 elements and one aspheric surface. The focal
length is 51.5 to 242.46 mm at f/4.45 to 6.35, with a half field of 16.3 to 3.4 degrees. The table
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
| 1 | 51.5 | 4.45 | 16.3 | 7.439 | 52.75 | 8.81 | 5.129 | 15.999707 |
| 2 | 146.99 | 5.16 | 5.5 | 53.047 | 17.177 | 7.217 | 16.686 | 15.98971 |
| 3 | 242.46 | 6.35 | 3.4 | 60.838 | 2.577 | 3.78 | 36.933 | 15.959494 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.77666 | 2 | 1.8919 / 37.1 | element 1 |
| 2 | 66.26478 | 8.804 | 1.49782 / 82.6 | element 2 |
| 3 | -157.07732 | 0.15 | air |  |
| 4 | 56.71957 | 3.051 | 1.48749 / 70.3 | element 3 |
| 5 | 72.61791 | d5 | air |  |
| 6 | -136.32692 | 1.5 | 1.618 / 63.3 | element 4 |
| 7 | 90.78344 | 1.745 | air |  |
| 8 | -67.4603 | 1.5 | 1.618 / 63.3 | element 5 |
| 9 | 43.53314 | 2.942 | 1.84666 / 23.8 | element 6 |
| 10 | 121.70198 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 21.27766 | 6.876 | 1.55332 / 71.7 | element 7, asphere |
| 13 | -187.46379 | 9.566 | air |  |
| 14 | 22.50666 | 4.454 | 1.49782 / 82.6 | element 8 |
| 15 | -22.13521 | 1.5 | 1.95375 / 32.3 | element 9 |
| 16 | 21.56753 | 6.178 | air |  |
| 17 | 40.28651 | 5.404 | 1.69895 / 30.1 | element 10 |
| 18 | -39.80095 | d18 | air |  |
| 19 | -31.69688 | 2.781 | 1.62004 / 36.4 | element 11 |
| 20 | -20.94278 | 5.719 | air |  |
| 21 | -17.59612 | 1.5 | 1.618 / 63.3 | element 12 |
| 22 | 128.08217 | d22 | air |  |
| 23 | -151.04365 | 2.691 | 1.48749 / 70.3 | element 13 |
| 24 | -69.67045 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -5.26085E-06 | -1.54081E-09 | -2.6426E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.998 | mm | 0.064 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.3 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 146.99 | mm | 0.588 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.987 | mm | 0.0735 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 242.46 | mm | 0.97 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.953 | mm | 0.121 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
