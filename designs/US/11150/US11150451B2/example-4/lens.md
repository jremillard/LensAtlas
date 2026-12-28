# Zoom lens, 12 elements, 51.5 to 242.48 mm, f/4.49 to 6.35

- lens: US11150451B2/example-4
- source: US11150451B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5 to 242.48
- f_number: 4.49 to 6.35
- half_field_deg: 16.3 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 12 elements and one aspheric surface. The focal
length is 51.5 to 242.48 mm at f/4.49 to 6.35, with a half field of 16.3 to 3.4 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 4.49 | 16.3 | 1.668 | 44.006 | 18.405 | 20.072991 |
| 2 | 146.99 | 5.19 | 5.6 | 40.693 | 12.587 | 11.365 | 36.477807 |
| 3 | 242.48 | 6.35 | 3.4 | 48.933 | 2.432 | 2.283 | 65.18192 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.55125 | 2.8 | 1.48749 / 70.3 | element 1 |
| 2 | 111.14411 | 0.15 | air |  |
| 3 | 63.92316 | 2 | 1.91082 / 35.2 | element 2 |
| 4 | 42.96816 | 7.327 | 1.49782 / 82.6 | element 3 |
| 5 | -291.62059 | d5 | air |  |
| 6 | 1504.0893 | 1.5 | 1.71476 / 54.4 | element 4 |
| 7 | 66.05775 | 2.065 | air |  |
| 8 | -53.66495 | 1.5 | 1.618 / 63.3 | element 5 |
| 9 | 40.89287 | 0.277 | air |  |
| 10 | 42.28895 | 2.955 | 1.80809 / 22.7 | element 6 |
| 11 | 141.93243 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 25.82873 | 4.154 | 1.61881 / 63.9 | element 7, asphere |
| 14 | 958.79702 | 9.656 | air |  |
| 15 | 116.29028 | 1.5 | 2.001 / 29.1 | element 8 |
| 16 | 21.19932 | 4.178 | 1.49782 / 82.6 | element 9 |
| 17 | -79.1984 | 7.501 | air |  |
| 18 | 86.66199 | 2.649 | 1.78408 / 26.5 | element 10 |
| 19 | -168.51191 | d19 | air |  |
| 20 | -79.67614 | 2.749 | 1.80809 / 22.7 | element 11 |
| 21 | -33.68051 | 4.721 | air |  |
| 22 | -26.62702 | 1.5 | 1.83481 / 42.7 | element 12 |
| 23 | 109.98588 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -5.91135E-06 | -4.94128E-09 | 1.13438E-11 | -9.44997E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.073 | mm | 0.0803 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.3 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 146.99 | mm | 0.588 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.479 | mm | 0.146 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 242.48 | mm | 0.97 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.178 | mm | 0.261 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
