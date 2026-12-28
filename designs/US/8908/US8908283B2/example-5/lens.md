# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.8 to 6.2

- lens: US8908283B2/example-5
- source: US8908283B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.8 to 6.2
- half_field_deg: 39.25 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus, and method for
forming image by the optical system". It has 12 elements and one aspheric surface. The focal length
is 18.5 to 53.4 mm at f/3.8 to 6.2, with a half field of 39.25 to 14.9 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.8 | 39.25 | 32.3 | 2.71 | 16.54 | 38.132532 |
| 2 | 35.3 | 5.3 | 22.1 | 9.65 | 8.06 | 11.19 | 55.126298 |
| 3 | 53.4 | 6.2 | 14.9 | 2.18 | 12.3 | 6.96 | 73.730631 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.5513 | 1.9 | 1.5168 / 64.1 | element 1 |
| 2 | 15.6014 | 0.17 | 1.55389 / 38.1 | element 2 |
| 3 | 13.3 | 10 | air | asphere |
| 4 | -203.6563 | 1.5 | 1.62299 / 58.2 | element 3 |
| 5 | 35.4686 | 1.1 | air |  |
| 6 | 29.5562 | 3.1 | 1.78472 / 25.7 | element 4 |
| 7 | 74.7181 | d7 | air |  |
| 8 | 59.7272 | 0.9 | 1.84666 / 23.8 | element 5 |
| 9 | 23.3566 | 4.3 | 1.51823 / 58.9 | element 6 |
| 10 | -28.6402 | 0.1 | air |  |
| 11 | 19.3966 | 1.8 | 1.51823 / 58.9 | element 7 |
| 12 | 52.8204 | d12 | air |  |
| 13 | infinity | 2.9 | air | stop |
| 14 | -43.5025 | 2.75 | 1.94595 / 18 | element 8 |
| 15 | -17.9969 | 0.8 | 1.85 / 32.4 | element 9 |
| 16 | 111.8314 | d16 | air |  |
| 17 | infinity | 3.2 | 1.51742 / 52.3 | element 10 |
| 18 | -23.6843 | 0.1 | air |  |
| 19 | 100.1845 | 5.7 | 1.497 / 81.6 | element 11 |
| 20 | -16.586 | 1.3 | 1.85026 / 32.4 | element 12 |
| 21 | -55.6622 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.6205E-05 | 5.9408E-08 | -4.881E-11 | 7.6103E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.14 | mm | 0.153 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.25 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 35.3 | mm | 0.141 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.12 | mm | 0.22 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.74 | mm | 0.295 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
