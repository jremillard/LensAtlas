# Camera lens, 20 elements, 71.4 mm, f/4.1

- lens: US8441739B2/example-3
- source: US8441739B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.4
- f_number: 4.1
- half_field_deg: 17.23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method of manufacturing zoom optical system". It has 20 elements and one aspheric surface. The focal
length is 71.4 mm at f/4.1, with a half field of 17.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.233 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.299 | 3.1 | 1.48749 / 70.4 | element 1 |
| 2 | 875.3645 | 1.5 | air |  |
| 3 | 152.4026 | 2 | 1.90366 / 31.27 | element 2 |
| 4 | 83.2796 | 5.9 | 1.49782 / 82.52 | element 3 |
| 5 | -295.6182 | 0.1 | air |  |
| 6 | 67.8904 | 5 | 1.49782 / 82.52 | element 4 |
| 7 | 445.0552 | 1.5 | air |  |
| 8 | 252.9956 | 2 | 1.638731 / 56.93 | element 5 |
| 9 | 140.7312 | 1.95 | air |  |
| 10 | -1759.9066 | 1.45 | 1.8208 / 42.6 | element 6 |
| 11 | 42.2575 | 4.0493 | air | asphere |
| 12 | -69.0136 | 1.25 | 1.603001 / 65.46 | element 7 |
| 13 | 40.184 | 3.8171 | 1.84666 / 23.78 | element 8 |
| 14 | -276.1554 | 1.1764 | air |  |
| 15 | -62.0184 | 1.25 | 1.772499 / 49.61 | element 9 |
| 16 | 469.7053 | 20.437 | air |  |
| 17 | 281.3799 | 5.5016 | 1.719995 / 50.23 | element 10 |
| 18 | -32.3692 | 1.4 | 1.90366 / 31.27 | element 11 |
| 19 | -66.3391 | 20.686 | air |  |
| 20 | infinity | 0.4 | air | stop |
| 21 | 50.0344 | 5 | 1.804 / 46.57 | element 12 |
| 22 | 3065.4479 | 0.3 | air |  |
| 23 | 34.9606 | 5.5 | 1.49782 / 82.52 | element 13 |
| 24 | -144.0312 | 1.997 | 1.90366 / 31.27 | element 14 |
| 25 | 40.4149 | 14.55 | air |  |
| 26 | infinity | 2.4 | air |  |
| 27 | 97.9375 | 4.1737 | 1.805181 / 25.43 | element 15 |
| 28 | -42.1393 | 1.2 | 1.603112 / 60.67 | element 16 |
| 29 | 67.8195 | 4 | air |  |
| 30 | -198.3164 | 1.2 | 2.00069 / 25.45 | element 17 |
| 31 | 62.5639 | 0.9 | air |  |
| 32 | infinity | 2.0016 | air |  |
| 33 | 84.5408 | 4.6 | 1.58913 / 61.16 | element 18 |
| 34 | -84.5408 | 0.7 | air |  |
| 35 | 71.0475 | 5 | 1.712995 / 53.88 | element 19 |
| 36 | -71.0472 | 5.7414 | air |  |
| 37 | -42.5291 | 2.04 | 1.834 / 37.16 | element 20 |
| 38 | -165.3314 | 64.014811 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | 0.4043 | -5.202E-07 | -5.3306E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.4 | mm | 0.286 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 64 | mm | 0.256 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.233 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
