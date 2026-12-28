# Zoom lens, 12 elements, 16.48 to 130.95 mm, f/3.6 to 5.81

- lens: US8922907B2/example-2
- source: US8922907B2
- example: Example 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 130.95
- f_number: 3.6 to 5.81
- half_field_deg: 42.21 to 6.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system and imaging
apparatus". It has 12 elements and 2 aspheric surfaces. The focal length is 16.48 to 130.95 mm at
f/3.6 to 5.81, with a half field of 42.21 to 6.12 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.6 | 42.212 | 1.578 | 18.799 | 23.243 | 37.997681 |
| 2 | 33 | 4.366 | 22.971 | 14.17 | 10.039 | 9.584 | 53.518939 |
| 3 | 130.95 | 5.813 | 6.117 | 39.258 | 0.8 | 1.1 | 85.556988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.3269 | 1.3 | 1.92286 / 20.8 | element 1 |
| 2 | 71.1226 | 4.64 | 1.618 / 63.33 | element 2 |
| 3 | -374.1152 | 0.1 | air |  |
| 4 | 45.1739 | 2.57 | 1.816 / 46.62 | element 3 |
| 5 | 97.8402 | d5 | air |  |
| 6 | 97.8402 | 1.15 | 1.816 / 46.62 | element 4, asphere |
| 7 | 12.2294 | 5.33 | air |  |
| 8 | -33.9525 | 0.75 | 1.883 / 40.77 | element 5 |
| 9 | 36.9369 | 0.1 | air |  |
| 10 | 25.7232 | 3.47 | 1.8081 / 22.76 | element 6 |
| 11 | -28.3901 | 1.59 | air |  |
| 12 | -16.5711 | 0.75 | 1.883 / 40.77 | element 7 |
| 13 | -35.4645 | d13 | air |  |
| 14 | infinity | 1.6 | air | stop |
| 15 | 32.9344 | 0.8 | 1.91082 / 35.25 | element 8 |
| 16 | 23.1087 | 0.32 | air |  |
| 17 | 25.7959 | 2.92 | 1.5186 / 69.98 | element 9 |
| 18 | -62.2226 | d18 | air |  |
| 19 | 23.1617 | 7.95 | 1.55332 / 71.69 | element 10 |
| 20 | 199.7331 | 4.59 | air |  |
| 21 | 80.5756 | 3 | 1.91082 / 35.25 | element 11, asphere |
| 22 | 20.932 | 0.45 | air |  |
| 23 | 22.9375 | 10 | 1.497 / 81.54 | element 12 |
| 24 | -33.2396 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | 1.60211E-05 | -1.53658E-08 | 5.63158E-12 | 4.04797E-13 |
| 21 | 0.9951 | -1.2831E-05 | 3.59226E-09 | -9.0218E-11 | 3.64952E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 33 | mm | 0.132 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.52 | mm | 0.214 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 130.95 | mm | 0.524 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 85.559 | mm | 0.342 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
