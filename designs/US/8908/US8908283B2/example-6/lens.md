# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 6

- lens: US8908283B2/example-6
- source: US8908283B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6 to 6
- half_field_deg: 39.2 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus, and method for
forming image by the optical system". It has 12 elements and one aspheric surface. The focal length
is 18.5 to 53.4 mm at f/3.6 to 6, with a half field of 39.2 to 14.9 degrees. The table gives 3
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
| 1 | 18.5 | 3.6 | 39.2 | 32.3 | 2.71 | 16.54 | 38.132388 |
| 2 | 35.3 | 5.2 | 22.1 | 9.65 | 8.06 | 11.19 | 55.1738 |
| 3 | 53.4 | 6 | 14.9 | 2.18 | 12.3 | 6.96 | 73.870841 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.5513 | 1.9 | 1.5168 / 64.1 | element 1 |
| 2 | 15.6014 | 0.17 | 1.55389 / 38.1 | element 2 |
| 3 | 13.3 | 10 | air | asphere |
| 4 | -180.3836 | 1.5 | 1.62299 / 58.2 | element 3 |
| 5 | 36.7979 | 1.1 | air |  |
| 6 | 29.8103 | 3.1 | 1.78472 / 25.7 | element 4 |
| 7 | 74.7181 | d7 | air |  |
| 8 | 50.5666 | 0.9 | 1.84666 / 23.8 | element 5 |
| 9 | 21.7186 | 4.3 | 1.51823 / 58.9 | element 6 |
| 10 | -29.0198 | 0.1 | air |  |
| 11 | 19.2917 | 1.8 | 1.51823 / 58.9 | element 7 |
| 12 | 46.5501 | d12 | air |  |
| 13 | infinity | 2.9 | air | stop |
| 14 | -40.1312 | 2.75 | 2.0017 / 20.7 | element 8 |
| 15 | -15.5486 | 0.8 | 1.898 / 34 | element 9 |
| 16 | 152.9489 | d16 | air |  |
| 17 | infinity | 3.2 | 1.51742 / 52.3 | element 10 |
| 18 | -23.8646 | 0.1 | air |  |
| 19 | 101.1522 | 5.7 | 1.497 / 81.6 | element 11 |
| 20 | -16.5227 | 1.3 | 1.85026 / 32.4 | element 12 |
| 21 | -54.1237 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.6205E-05 | 5.9408E-08 | -4.881E-11 | 7.6103E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.14 | mm | 0.153 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.2 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 35.3 | mm | 0.141 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.17 | mm | 0.221 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.88 | mm | 0.296 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
