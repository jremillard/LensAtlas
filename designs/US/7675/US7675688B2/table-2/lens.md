# Zoom lens, 8 elements, 4.33 to 17.19 mm, f/2.64 to 6.21

- lens: US7675688B2/table-2
- source: US7675688B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 17.19
- f_number: 2.64 to 6.21
- half_field_deg: 43.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical device with zoom lens
system, and method of manufacturing zoom lens system". It has 8 elements and 4 aspheric surfaces.
The focal length is 4.33 to 17.19 mm at f/2.64 to 6.21, with a half field of 43.86 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.64 | 43.86 | 13.5732 | 4.4992 | 0.523917 |
| 2 | 8.6 | not given | 21.93 | 4.8966 | 9.5387 | 0.523638 |
| 3 | 17.19 | 6.21 | 43.86 | 0.5 | 19.6767 | 0.522558 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.1083 | 1 | 1.8208 / 42.71 | element 1 |
| 2 | 4.7853 | 4.1 | air | asphere |
| 3 | -49.9918 | 0.7 | 1.48749 / 70.45 | element 2 |
| 4 | 24.8321 | 0.1 | air |  |
| 5 | 12.2474 | 1.65 | 1.84666 / 23.78 | element 3 |
| 6 | 40.4933 | d6 | air |  |
| 7 | 5.7928 | 1.5 | 1.80139 / 45.46 | element 4, asphere |
| 8 | 51.9966 | 0.5 | air |  |
| 9 | infinity | -0.4 | air | stop |
| 10 | 6.0016 | 1.8 | 1.71999 / 50.24 | element 5 |
| 11 | 89.1648 | 0.4 | 2.0033 / 28.27 | element 6 |
| 12 | 3.3191 | 0.37 | air |  |
| 13 | 4.702 | 1.7 | 1.49782 / 82.56 | element 7, asphere |
| 14 | 26.1703 | d14 | air | asphere |
| 15 | 14.7916 | 1.85 | 1.49782 / 82.56 | element 8 |
| 16 | -27.0686 | 1.1894 | air |  |
| 17 | infinity | 0.25 | 1.5168 / 64.12 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8383 | 3.718E-04 | 8.8555E-06 | -1.1321E-07 | 4.4606E-09 |
| 7 | -0.5382 | 2.392E-05 | 0 | 0 | 0 |
| 13 | 1.0956 | 9.6783E-04 | 1.1876E-04 | 0 | 0 |
| 14 | 133.0788 | 2.0102E-03 | 2.2415E-04 | -3.0406E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5242 | mm | 0.006 | printed | lens table of Table 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.86 deg, position 1 | 3.9 | mm | 0.078 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 8.6 | mm | 0.051 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5242 | mm | 0.006 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 17.19 | mm | 0.0688 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5242 | mm | 0.0086 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
