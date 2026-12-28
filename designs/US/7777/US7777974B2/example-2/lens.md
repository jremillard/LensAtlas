# Camera lens, 11 elements, 62 mm, f/3.05

- lens: US7777974B2/example-2
- source: US7777974B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 62
- f_number: 3.05
- half_field_deg: 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Macro lens, optical apparatus, and method for
manufacturing the macro lens". It has 11 elements and one aspheric surface. The focal length is 62
mm at f/3.05, with a half field of 19.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.161 | 1.2 | 1.6228 / 57.03 | element 1 |
| 2 | 21.083 | 4.36 | air |  |
| 3 | 26.415 | 4.45 | 1.834 / 37.17 | element 2 |
| 4 | -94.687 | 1.59 | air |  |
| 5 | 23.149 | 2.88 | 1.603 / 65.47 | element 3 |
| 6 | 74.335 | 1.19 | air |  |
| 7 | -116.105 | 1.2 | 1.72825 / 28.46 | element 4 |
| 8 | 20.056 | 2.92 | air |  |
| 9 | infinity | 4.47 | air | stop |
| 10 | -38.008 | 1.2 | 1.78472 / 25.68 | element 5 |
| 11 | 155.775 | 3.83 | 1.795 / 45.3 | element 6 |
| 12 | -28.126 | 0.2 | air |  |
| 13 | 317.461 | 2.26 | 1.816 / 46.63 | element 7 |
| 14 | -61.987 | 1.5 | air |  |
| 15 | -209.108 | 1.84 | 1.84666 / 23.78 | element 8 |
| 16 | -71.146 | 1.2 | 1.6968 / 55.52 | element 9 |
| 17 | 30.031 | 13.06 | air | asphere |
| 18 | 51.485 | 5.55 | 1.6228 / 57.03 | element 10 |
| 19 | -102.566 | 3.38 | 1.84666 / 23.78 | element 11 |
| 20 | -155.457 | 38.008007 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -0.0513 | -3.3372E-06 | -4.3043E-09 | 9.7535E-11 | -5.9305E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 62 | mm | 0.248 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38 | mm | 0.152 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.4 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
