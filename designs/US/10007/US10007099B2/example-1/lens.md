# Zoom lens, 13 elements, 14.26 to 99.05 mm, f/3.5 to 5.6

- lens: US10007099B2/example-1
- source: US10007099B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.26 to 99.05
- f_number: 3.5 to 5.6
- half_field_deg: 37.19 to 6.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Variable-magnification optical system, imaging
optical device, and digital appliance". It has 13 elements and 4 aspheric surfaces. The focal length
is 14.26 to 99.05 mm at f/3.5 to 5.6, with a half field of 37.19 to 6.23 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.26 | 3.5 | 37.186 | 2 | 23.992 | 2.489 | 2.594 | 3.63 | 1.123586 |
| 2 | 37.58 | 5 | 16.056 | 14.277 | 8.813 | 3.893 | 7.308 | 4.364 | 1.252191 |
| 3 | 99.05 | 5.6 | 6.231 | 26.978 | 2 | 13.003 | 2 | 5.723 | 1.057977 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.353 | 1.2 | 1.8467 / 23.78 | element 1 |
| 2 | 34.674 | 6.416 | 1.497 / 81.61 | element 2 |
| 3 | 402.87 | 0.1 | air |  |
| 4 | 38.442 | 4.236 | 1.6968 / 55.46 | element 3 |
| 5 | 191.178 | d5 | air |  |
| 6 | 312.305 | 0.8 | 1.9108 / 35.25 | element 4 |
| 7 | 11.384 | 4.798 | air |  |
| 8 | -33.732 | 0.8 | 1.7725 / 49.62 | element 5 |
| 9 | 34.947 | 0.1 | air |  |
| 10 | 21.959 | 3.793 | 1.8467 / 23.78 | element 6 |
| 11 | -24.154 | 0.854 | air |  |
| 12 | -18.083 | 0.8 | 1.8348 / 42.72 | element 7 |
| 13 | -130.439 | d13 | air |  |
| 14 | infinity | 0.1 | air | stop |
| 15 | 15 | 2.454 | 1.7308 / 40.5 | element 8, asphere |
| 16 | -64.765 | 3.097 | air | asphere |
| 17 | -97.252 | 0.8 | 1.9037 / 31.31 | element 9 |
| 18 | 11.577 | 4.36 | 1.497 / 81.61 | element 10 |
| 19 | -12.667 | d19 | air |  |
| 20 | -968.683 | 3.846 | 1.5831 / 59.38 | element 11, asphere |
| 21 | -35.765 | d21 | air | asphere |
| 22 | -66.082 | 0.8 | 1.8348 / 42.72 | element 12 |
| 23 | 22.247 | d23 | air |  |
| 24 | 35.757 | 2.171 | 1.6727 / 32.17 | element 13 |
| 25 | -658.266 | 13.5 | air |  |
| 26 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 7.4222E-06 | -9.8313E-09 | 1.9918E-09 |
| 16 | 0 | 8.6528E-05 | -1.1015E-08 | -1.3227E-10 |
| 20 | 0 | -1.1988E-04 | -9.386E-07 | 0 |
| 21 | 0 | -1.2049E-04 | -6.4789E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.26 | mm | 0.057 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.05 | mm | 0.00713 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.186 deg, position 1 | 9.717 | mm | 0.194 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 37.58 | mm | 0.15 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 99.05 | mm | 0.396 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 1.12359). The
  patent means something else, or the number was misread.
