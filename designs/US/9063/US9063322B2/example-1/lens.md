# Zoom lens, 12 elements, 5.661 to 56.614 mm, f/2.83 to 5.91

- lens: US9063322B2/example-1
- source: US9063322B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.661 to 56.614
- f_number: 2.83 to 5.91
- half_field_deg: 35.2 to 4.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 12
elements and 4 aspheric surfaces. The focal length is 5.661 to 56.614 mm at f/2.83 to 5.91, with a
half field of 35.2 to 4.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.661 | 2.83 | 35.2 | 1 | 14.726 | 3.112 | 1 |
| 2 | 17.903 | 4.54 | 12.6 | 8.985 | 7.235 | 3.456 | 5.887 |
| 3 | 56.614 | 5.91 | 4.04 | 16.623 | 0.8 | 5.566 | 6.897 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.574161 | 1 | 2.00069 / 25.46 | element 1 |
| 2 | 33.851722 | 3.5 | 1.5924 / 68.4 | element 2 |
| 3 | -58.107266 | 0.1 | air |  |
| 4 | 20.719807 | 2.5 | 1.5924 / 68.4 | element 3 |
| 5 | 69.28104 | d5 | air |  |
| 6 | -70.871893 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 6.821939 | 2 | air |  |
| 8 | -27.934254 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 6.279334 | 2.2 | 1.84666 / 23.78 | element 6 |
| 10 | -54.898934 | d10 | air |  |
| 11 | 5.604211 | 2.2 | 1.5168 / 64.2 | element 7 |
| 12 | -11.702347 | 0.6 | 2.00069 / 25.46 | element 8 |
| 13 | -57.724423 | 0.2 | air |  |
| 14 | 12.320857 | 1 | 1.50957 / 56.36 | element 9, asphere |
| 15 | -17.201229 | 1.07 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 20.871946 | 1.6 | 1.50957 / 56.36 | element 10, asphere |
| 18 | -5.996654 | 0.4 | air | asphere |
| 19 | -3.508368 | 0.6 | 1.883 / 40.8 | element 11 |
| 20 | 5.502244 | 1.6 | 1.58144 / 40.89 | element 12 |
| 21 | -9.893763 | d21 | air |  |
| 22 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 23 | infinity | 2.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -2.0689E-03 | 3.8147E-03 | -9.2052E-03 | 7.7691E-03 | -4.0019E-03 | 1.2109E-03 | -2.0417E-04 |
| 15 | 0 | 0 | -1.657E-03 | 0 | -3.7118E-05 | 0 | -4.944E-06 | 0 |
| 17 | 0 | 0 | -2.2611E-03 | 0 | -7.4913E-04 | 0 | 2.9531E-04 | 0 |
| 18 | 0 | -7.4573E-03 | 1.0013E-02 | -2.4553E-02 | 3.7743E-02 | -4.3187E-02 | 2.8636E-02 | -9.6849E-03 |

| surface | A10 |
|---|---|
| 14 | 1.4526E-05 |
| 15 | -1.2738E-08 |
| 17 | -5.0926E-05 |
| 18 | 1.2812E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.661 | mm | 0.0226 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.903 | mm | 0.0716 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 56.614 | mm | 0.226 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
