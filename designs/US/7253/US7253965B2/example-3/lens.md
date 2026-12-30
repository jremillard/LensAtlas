# Zoom lens, 16 elements, 18.3 to 196 mm, f/3.32 to 5.95

- lens: US7253965B2/example-3
- source: US7253965B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.3 to 196
- f_number: 3.32 to 5.95
- half_field_deg: 39.07 to 4.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reduction". It has
16 elements and 4 aspheric surfaces. The focal length is 18.3 to 196 mm at f/3.32 to 5.95, with a
half field of 39.07 to 4.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d23 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 18.3 | 3.32 | 39.07 | 2.00001 | 31.55579 | 9.40857 | 39.000071 |
| 2 | 72 | 5.33 | 10.925 | 32.05608 | 9.21847 | 4.33178 | 78.752818 |
| 3 | 196 | 5.95 | 4.065 | 59.1362 | 1 | 3.16583 | 89.563942 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.961 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 71.326 | 7.5407 | 1.496999 / 81.54 | element 2 |
| 3 | -1309.8498 | 0.2 | air |  |
| 4 | 62.74 | 5.634 | 1.603001 / 65.44 | element 3 |
| 5 | 172.3159 | d5 | air |  |
| 6 | 3247.3313 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 350 | 1.4 | 1.816 / 46.62 | element 5 |
| 8 | 15.5519 | 7.2691 | air |  |
| 9 | -38.1063 | 1.4 | 1.816 / 46.62 | element 6 |
| 10 | 58.2259 | 0.2096 | air |  |
| 11 | 39.9359 | 4.0201 | 1.84666 / 23.78 | element 7 |
| 12 | -38.0549 | 0.6961 | air |  |
| 13 | -28.7047 | 1.4 | 1.816 / 46.62 | element 8 |
| 14 | -92.9967 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 41.2957 | 2.7565 | 1.48749 / 70.23 | element 9 |
| 17 | -49.312 | 0.4901 | air |  |
| 18 | 20.9493 | 4.621 | 1.496999 / 81.54 | element 10 |
| 19 | -41.7503 | 1.4 | 1.85026 / 32.35 | element 11 |
| 20 | 170.2856 | 2.2624 | air |  |
| 21 | -68.7491 | 1.8465 | 1.84666 / 23.78 | element 12, asphere |
| 22 | -31.9511 | 1.4 | 1.816 / 46.62 | element 13 |
| 23 | 107.0149 | d23 | air |  |
| 24 | 54.7472 | 7.6656 | 1.583129 / 59.46 | element 14, asphere |
| 25 | -19.8886 | 0.2 | air | asphere |
| 26 | -80.6973 | 3.5979 | 1.639999 / 60.08 | element 15 |
| 27 | -16.9513 | 1.6279 | 1.806098 / 40.92 | element 16 |
| 28 | 447.1115 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.4689E-05 | -5.0049E-08 | 2.3933E-10 | -5.1451E-13 |
| 21 | -6.497 | 2.6362E-06 | -3.0292E-08 | 4.3567E-10 | -1.8745E-12 |
| 24 | 9.2988 | -3.8684E-05 | -2.1002E-08 | -6.0877E-10 | -1.9087E-12 |
| 25 | -1.5656 | -1.5036E-05 | -3.4027E-08 | -2.1535E-10 | -1.7412E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.3 | mm | 0.0732 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.00002 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 72 | mm | 0.288 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 78.75226 | mm | 0.315 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.56258 | mm | 0.358 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The conic constant of surface 6 is printed as "914152", without its decimal point. The surface
  is almost plane, so it has no visible effect.
