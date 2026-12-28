# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.7 to 5.9

- lens: US8908283B2/example-8
- source: US8908283B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.7 to 5.9
- half_field_deg: 39 to 14.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus, and method for
forming image by the optical system". It has 12 elements and one aspheric surface. The focal length
is 18.5 to 53.4 mm at f/3.7 to 5.9, with a half field of 39 to 14.85 degrees. The table gives 3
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
| 1 | 18.5 | 3.7 | 39 | 32.95 | 2.5 | 16.46 | 38.341239 |
| 2 | 35.2 | 5 | 22.1 | 10.3 | 7.85 | 11.1 | 54.452898 |
| 3 | 53.4 | 5.9 | 14.85 | 2.83 | 12.08 | 6.87 | 72.53535 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.1562 | 1.9 | 1.5168 / 64.1 | element 1 |
| 2 | 15.5 | 0.17 | 1.55389 / 38.1 | element 2 |
| 3 | 13.3 | 10 | air | asphere |
| 4 | -183.9004 | 1.5 | 1.62299 / 58.2 | element 3 |
| 5 | 53.4327 | 1.1 | air |  |
| 6 | 29.8607 | 3.1 | 2.0017 / 20.7 | element 4 |
| 7 | 44.5512 | d7 | air |  |
| 8 | 34.0508 | 0.9 | 1.84666 / 23.8 | element 5 |
| 9 | 18.0131 | 4.2 | 1.51823 / 58.9 | element 6 |
| 10 | -30.6255 | 0.1 | air |  |
| 11 | 19.8978 | 1.9 | 1.51823 / 58.9 | element 7 |
| 12 | 40.4509 | d12 | air |  |
| 13 | infinity | 2.9 | air | stop |
| 14 | -36.2369 | 2.75 | 1.85026 / 32.4 | element 8 |
| 15 | -10.7239 | 0.8 | 1.804 / 46.6 | element 9 |
| 16 | 96.3187 | d16 | air |  |
| 17 | infinity | 3.2 | 1.51823 / 58.9 | element 10 |
| 18 | -24.2955 | 0.1 | air |  |
| 19 | 138.8999 | 5.2 | 1.48749 / 70.5 | element 11 |
| 20 | -16.5664 | 1.3 | 1.85026 / 32.4 | element 12 |
| 21 | -42.2488 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.4776E-05 | 7.6999E-08 | -1.4364E-10 | 9.056E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.35 | mm | 0.153 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.0 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 35.2 | mm | 0.141 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.44 | mm | 0.218 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.52 | mm | 0.29 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
