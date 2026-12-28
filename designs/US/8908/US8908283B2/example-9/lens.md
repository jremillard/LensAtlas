# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.7 to 5.9

- lens: US8908283B2/example-9
- source: US8908283B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.7 to 5.9
- half_field_deg: 39 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus, and method for
forming image by the optical system". It has 12 elements and one aspheric surface. The focal length
is 18.5 to 53.4 mm at f/3.7 to 5.9, with a half field of 39 to 14.9 degrees. The table gives 3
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
| 1 | 18.5 | 3.7 | 39 | 33.78 | 2.43 | 16.35 | 38.516392 |
| 2 | 35.2 | 5 | 22.1 | 11.13 | 7.79 | 10.99 | 54.605575 |
| 3 | 53.4 | 5.9 | 14.9 | 3.66 | 12.02 | 6.76 | 72.672049 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.5277 | 1.9 | 1.5168 / 64.1 | element 1 |
| 2 | 15.4284 | 0.17 | 1.55389 / 38.1 | element 2 |
| 3 | 13.345 | 10 | air | asphere |
| 4 | -203.2133 | 1.5 | 1.62299 / 58.2 | element 3 |
| 5 | 70.4202 | 1.1 | air |  |
| 6 | 27.2078 | 3.1 | 2.14352 / 17.8 | element 4 |
| 7 | 33.038 | d7 | air |  |
| 8 | 34.2985 | 0.9 | 1.84666 / 23.8 | element 5 |
| 9 | 17.981 | 4.2 | 1.51823 / 58.9 | element 6 |
| 10 | -30.6254 | 0.1 | air |  |
| 11 | 19.4154 | 1.9 | 1.51823 / 58.9 | element 7 |
| 12 | 38.9724 | d12 | air |  |
| 13 | infinity | 2.9 | air | stop |
| 14 | -37.8261 | 2.75 | 1.85026 / 32.4 | element 8 |
| 15 | -10.7739 | 0.8 | 1.804 / 46.6 | element 9 |
| 16 | 86.6088 | d16 | air |  |
| 17 | infinity | 3.2 | 1.51823 / 58.9 | element 10 |
| 18 | -25.3312 | 0.1 | air |  |
| 19 | 140.4429 | 5.2 | 1.48749 / 70.5 | element 11 |
| 20 | -16.6752 | 1.3 | 1.85026 / 32.4 | element 12 |
| 21 | -40.5396 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.4722E-05 | 7.9219E-08 | -1.4112E-10 | 8.5922E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.51 | mm | 0.154 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.0 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 35.2 | mm | 0.141 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.61 | mm | 0.218 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.69 | mm | 0.291 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
