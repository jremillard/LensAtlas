# Zoom lens, 16 elements, 10.3 to 97 mm, f/4.12 to 6.48

- lens: US9989744B2/example-5
- source: US9989744B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 97
- f_number: 4.12 to 6.48
- half_field_deg: 43.07 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and method for producing variable magnification optical system". It has 16 elements and 2
aspheric surfaces. The focal length is 10.3 to 97 mm at f/4.12 to 6.48, with a half field of 43.07
to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d17 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.12 | 43.07103 | 2.28937 | 13.12572 | 6.29895 | 2.43367 | 6.60623 | 13.448981 |
| 2 | 50.00001 | 5.81 | 9.11914 | 28.97477 | 3.71901 | 3.32684 | 5.40578 | 3.3 | 30.805751 |
| 3 | 96.99995 | 6.48 | 4.70123 | 38.62002 | 2 | 1.4 | 7.33262 | 3.3 | 31.84525 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 251.8446 | 1.6 | 1.95 / 29.37 | element 1 |
| 2 | 36.8495 | 7.9 | 1.49782 / 82.57 | element 2 |
| 3 | -162.8867 | 0.1 | air |  |
| 4 | 41.6898 | 5.75 | 1.883 / 40.66 | element 3 |
| 5 | 7827.271 | d5 | air |  |
| 6 | -808.8261 | 1 | 1.883 / 40.66 | element 4 |
| 7 | 9.5148 | 3.6 | air |  |
| 8 | -15.5435 | 1 | 1.883 / 40.66 | element 5 |
| 9 | 143.0303 | 0.1 | air |  |
| 10 | 28.6318 | 3.05 | 1.80809 / 22.74 | element 6 |
| 11 | -13.3111 | 0.25 | air |  |
| 12 | -12.1771 | 1 | 1.83481 / 42.73 | element 7 |
| 13 | -36.4394 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 27.0772 | 1 | 2.00069 / 25.46 | element 8 |
| 16 | 15.7705 | 2.5 | 1.744 / 44.8 | element 9 |
| 17 | -35.2142 | d17 | air |  |
| 18 | 12.6941 | 2.95 | 1.49782 / 82.57 | element 10 |
| 19 | -24.8876 | 1 | 1.84666 / 23.8 | element 11 |
| 20 | 775.1758 | 2.15 | air |  |
| 21 | -227.655 | 1 | 1.8061 / 40.97 | element 12, asphere |
| 22 | 8.8217 | 2.2 | 1.84666 / 23.8 | element 13 |
| 23 | 19.584 | d23 | air |  |
| 24 | 15 | 3.15 | 1.58313 / 59.42 | element 14, asphere |
| 25 | -23.9888 | 0.1 | air |  |
| 26 | -509.6518 | 4.2 | 1.58144 / 40.98 | element 15 |
| 27 | -7.8594 | 1 | 1.954 / 33.46 | element 16 |
| 28 | -200 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | -21 | 1.61374E-05 | -2.79859E-08 | -1.22068E-09 | 0 |
| 24 | 2.6281 | -1.21377E-04 | -7.10924E-07 | 1.36403E-08 | -4.10781E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.44928 | mm | 0.0538 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.07103 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 50.00001 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.80693 | mm | 0.123 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 96.99995 | mm | 0.388 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.84677 | mm | 0.127 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
