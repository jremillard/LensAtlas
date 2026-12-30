# Zoom lens, 10 elements, 6.307 to 18.907 mm, f/3.5 to 3.91

- lens: US7113346B1/example
- source: US7113346B1
- example: Example, table 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.307 to 18.907
- f_number: 3.5 to 3.91
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Variable magnification optical
system". It has 10 elements and 3 aspheric surfaces. The focal length is 6.307 to 18.907 mm at f/3.5
to 3.91. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d11 | d16 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 6.307 | 3.5 | 0.9 | 8.381 | 6.055 | 5.543 | 0.5302348 |
| 2 | 10.006 | 3.7 | 4.163 | 5.118 | 3.112 | 8.486 | 0.5190005 |
| 3 | 18.907 | 3.91 | 8.059 | 1.222 | 1.145 | 10.453 | 0.5284367 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.612 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 10.565 | 2.6 | air |  |
| 3 | infinity | 9 | 1.84666 / 23.78 | plate |
| 4 | infinity | 0.1 | air |  |
| 5 | 14.525 | 2.1 | 1.6935 / 53.34 | element 2 |
| 6 | -20.733 | d6 | air | asphere |
| 7 | -34.71 | 0.8 | 1.883 / 40.79 | element 3 |
| 8 | 7.431 | 1.25 | air |  |
| 9 | -11.985 | 0.8 | 1.5168 / 64.2 | element 4 |
| 10 | 7.833 | 1.4 | 1.84666 / 23.78 | element 5 |
| 11 | 67.126 | d11 | air |  |
| 12 | infinity | 0.12 | air | stop |
| 13 | 5.734 | 2.1 | 1.62299 / 58.12 | element 6 |
| 14 | -49.673 | 0.5 | air |  |
| 15 | 159.819 | 0.7 | 1.584 / 31 | element 7 |
| 16 | 9.845 | d16 | air | asphere |
| 17 | 12.138 | 0.7 | 1.84666 / 23.78 | element 8 |
| 18 | 5.778 | 2 | 1.58913 / 61.25 | element 9 |
| 19 | -42.491 | d19 | air |  |
| 20 | 10.132 | 1.7 | 1.53048 / 55.72 | element 10 |
| 21 | 15.083 | 3.3 | air | asphere |
| 22 | infinity | 1 | 1.5168 / 64.2 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.0485E-05 | -2.2188E-07 | 1.9223E-09 | -6.1379E-11 |
| 16 | 0 | 1.4999E-03 | 4.0636E-05 | 2.6461E-06 | 2.8612E-08 |
| 21 | 0 | 2.1538E-04 | 7.6744E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.307 | mm | 0.0252 | printed | Example, table 1 in text.md |
| f_2 | focal length | position 2 | 10.006 | mm | 0.04 | printed | Example, table 1 in text.md |
| f_3 | focal length | position 3 | 18.907 | mm | 0.0756 | printed | Example, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 3 and 4 are a prism that bends the light by 90 degrees; it is unfolded here.
- The table was read by an AI from the text of the patent and traced before it was taken.
