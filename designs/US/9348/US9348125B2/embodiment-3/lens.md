# Zoom lens, 13 elements, 1 to 2.709 mm, f/2.91

- lens: US9348125B2/embodiment-3
- source: US9348125B2
- example: Embodiment 3, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.709
- f_number: 2.91
- half_field_deg: 43.76 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 13 elements and 6 aspheric
surfaces. The focal length is 1 to 2.709 mm at f/2.91, with a half field of 43.76 to 17.67 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d16 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.91421 | 43.7626 | 1.7146 | 0.0921 | 0.2195 | 0.1858 | 0.2335 | 0.3363 | 0.3133 |
| 2 | 1.646 | 2.91427 | 28.2151 | 0.7206 | 0.1791 | 0.2059 | 0.1124 | 0.1224 | 0.3879 | 0.8165 |
| 3 | 2.7087 | 2.91443 | 17.6726 | 0.04 | 0.3223 | 0.1351 | 0.04 | 0.1013 | 0.6523 | 1.2404 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.0148 | 0.1002 | 1.713 / 53.9 | element 1 |
| 2 | 1.121 | 0.4471 | air |  |
| 3 | 8.9183 | 0.0801 | 1.5176 / 63.5 | element 2, asphere |
| 4 | 3.1158 | 0.008 | air | asphere |
| 5 | 2.4562 | 0.1513 | 1.84666 / 23.8 | element 3 |
| 6 | 4.6266 | d6 | air |  |
| 7 | 1.9438 | 0.1625 | 1.8042 / 46.5 | element 4 |
| 8 | 15.9533 | 0.008 | air |  |
| 9 | 1.2499 | 0.0481 | 1.68893 / 31.2 | element 5 |
| 10 | 0.7672 | 0.488 | 1.59282 / 68.6 | element 6 |
| 11 | -5.0841 | d11 | air |  |
| 12 | -3.0862 | 0.0401 | 1.71736 / 29.5 | element 7 |
| 13 | 6.8794 | d13 | air |  |
| 14 | infinity | 0.0801 | air | stop |
| 15 | -4.5997 | 0.0401 | 1.5176 / 63.5 | element 8, asphere |
| 16 | 1.6961 | d16 | air |  |
| 17 | 0.9088 | 0.0321 | 1.80518 / 25.5 | element 9 |
| 18 | 0.8097 | 0.2107 | 1.59282 / 68.6 | element 10 |
| 19 | -3.429 | 0.008 | air |  |
| 20 | 3.5561 | 0.0401 | 1.5176 / 63.5 | element 11, asphere |
| 21 | 16.1291 | d21 | air |  |
| 22 | -4.1698 | 0.0401 | 1.80998 / 40.9 | element 12, asphere |
| 23 | 1.3997 | d23 | air | asphere |
| 24 | 2.208 | 0.1263 | 1.84666 / 23.8 | element 13 |
| 25 | 6.2299 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.39591E-01 | 1.57113E-01 | 6.10397E-02 | -9.55628E-02 |
| 4 | 0 | -1.53839E-01 | 1.48948E-01 | 6.98606E-02 | -1.3201E-01 |
| 15 | 0 | 4.91866E-02 | -8.74159E-03 | 0 | 0 |
| 20 | 0 | -5.99569E-01 | 1.18464E-02 | -5.03098E-01 | 3.39957E+00 |
| 22 | 0 | -4.1273E-01 | 2.39373E-01 | 0 | 0 |
| 23 | 0 | -4.09324E-01 | 5.41195E-01 | 1.95838E-01 | 8.81046E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.7626 deg, position 1 | 0.867 | mm | 0.0173 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 1.646 | mm | 0.00658 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 2.7087 | mm | 0.0108 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
