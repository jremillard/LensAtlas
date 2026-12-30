# Zoom lens, 17 elements, 18.5 to 137.5 mm, f/3.37 to 5.87

- lens: US10670848B2/example-1
- source: US10670848B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 137.5
- f_number: 3.37 to 5.87
- half_field_deg: 39.05 to 5.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical device and
method for manufacturing variable power optical system". It has 17 elements and 3 aspheric surfaces.
The focal length is 18.5 to 137.5 mm at f/3.37 to 5.87, with a half field of 39.05 to 5.71 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d15 | d18 | d21 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.37 | 39.05 | 1.5 | 21.923 | 6.423 | 3.063 | 2.5 | 10.064 | 38.013392 |
| 2 | 69.5 | 5.07 | 11.19 | 28.095 | 5.441 | 4.512 | 4.974 | 6.346 | 6.218 | 69.756873 |
| 3 | 137.5 | 5.87 | 5.71 | 44.228 | 3 | 2 | 7.486 | 7.564 | 5 | 76.19941 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 198.0585 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 71.0593 | 8.436 | 1.59319 / 67.9 | element 2 |
| 3 | -281.2745 | 0.1 | air |  |
| 4 | 64.3516 | 4.808 | 1.816 / 46.62 | element 3 |
| 5 | 209.7899 | d5 | air |  |
| 6 | 91.7725 | 0.15 | 1.55389 / 38.23 | element 4, asphere |
| 7 | 87.5466 | 1.2 | 1.7725 / 49.61 | element 5 |
| 8 | 13.5061 | 5.769 | air |  |
| 9 | -35.0552 | 1 | 1.816 / 46.62 | element 6 |
| 10 | 42.8672 | 0.839 | air |  |
| 11 | 31.6462 | 5.245 | 1.84666 / 23.78 | element 7 |
| 12 | -26.4739 | 0.392 | air |  |
| 13 | -23.1802 | 1 | 1.883 / 40.76 | element 8 |
| 14 | 937.7494 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 28.1133 | 5 | 1.48749 / 70.4 | element 9, asphere |
| 17 | -30.8336 | 1 | 1.84666 / 23.78 | element 10 |
| 18 | -46.1545 | d18 | air |  |
| 19 | 34.2511 | 1 | 2.00069 / 25.45 | element 11 |
| 20 | 23.7294 | 5.4 | 1.49782 / 82.51 | element 12 |
| 21 | -34.5514 | d21 | air |  |
| 22 | -77.1085 | 1.4 | 1.7725 / 49.61 | element 13, asphere |
| 23 | 17.7029 | 2.768 | 1.84666 / 23.78 | element 14 |
| 24 | 31.2636 | d24 | air |  |
| 25 | 182.8242 | 3.97 | 1.57221 / 46.67 | element 15 |
| 26 | -34.4813 | 0.1 | air |  |
| 27 | 37.3517 | 6.951 | 1.48749 / 70.4 | element 16 |
| 28 | -21.1812 | 1.3 | 1.90265 / 35.7 | element 17 |
| 29 | -119.332 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 10.2598 | 6.09566E-06 | -4.17845E-08 | 1.5323E-10 | -3.43299E-13 |
| 16 | -1.5485 | -1.67764E-05 | 1.74753E-08 | -1.4282E-10 | 0 |
| 22 | -0.3275 | 8.48847E-06 | -1.22182E-08 | 1.81567E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.02 | mm | 0.152 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.05 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 69.5 | mm | 0.278 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.76 | mm | 0.279 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 137.5 | mm | 0.55 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.21 | mm | 0.305 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
