# Zoom lens, 14 elements, 16.48 to 33.75 mm, f/4.12

- lens: US10983315B2/example-6
- source: US10983315B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.75
- f_number: 4.12
- half_field_deg: 52.7 to 32.66
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and imaging apparatus". It has
14 elements and 6 aspheric surfaces. The focal length is 16.48 to 33.75 mm at f/4.12, with a half
field of 52.7 to 32.66 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 4.12 | 52.7 | 27.41 | 1.42 | 11.02 | 11.482574 |
| 2 | 24.02 | 4.12 | 42.01 | 11.26 | 3.2 | 9.24 | 19.147182 |
| 3 | 33.75 | 4.12 | 32.66 | 1.77 | 4.34 | 8.1 | 29.612196 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.054 | 2.5 | 1.76802 / 49.2 | element 1, asphere |
| 2 | 13.602 | 12 | air | asphere |
| 3 | 64.613 | 1.8 | 1.8322 / 40.1 | element 2, asphere |
| 4 | 35.368 | 2.86 | air | asphere |
| 5 | -127.884 | 1 | 1.59522 / 67.7 | element 3 |
| 6 | 57.293 | 0.2 | air |  |
| 7 | 37.99 | 5.72 | 1.8061 / 33.3 | element 4 |
| 8 | -124.87 | d8 | air |  |
| 9 | -78.343 | 2.41 | 1.78442 / 48.1 | element 5 |
| 10 | -45.72 | 1.71 | air |  |
| 11 | 21.878 | 4.06 | 1.77888 / 48.8 | element 6 |
| 12 | 197.854 | 2.82 | air |  |
| 13 | infinity | 2.67 | air | stop |
| 14 | -48.298 | 0.74 | 1.91138 / 35.2 | element 7 |
| 15 | 26.393 | 0.15 | air |  |
| 16 | 14.877 | 5.52 | 1.497 / 81.5 | element 8 |
| 17 | -42.678 | 0.15 | air |  |
| 18 | 21.573 | 1 | 1.8515 / 40.8 | element 9 |
| 19 | 11.767 | 8.22 | 1.5656 / 49.5 | element 10 |
| 20 | -10.812 | 1 | 1.8322 / 40.1 | element 11 |
| 21 | -48.387 | d21 | air | asphere |
| 22 | 322.013 | 1.12 | 1.83707 / 41.7 | element 12 |
| 23 | 28.916 | d23 | air | asphere |
| 24 | 47.935 | 7.55 | 1.5927 / 35.3 | element 13 |
| 25 | -70.015 | 1.1 | 1.83481 / 42.7 | element 14 |
| 26 | -321.558 | d26 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.1865E-05 | -2.3678E-08 | 1.1358E-11 | 1.1654E-14 | -1.9116E-18 |
| 2 | -1.0908 | 2.6285E-05 | 8.5778E-08 | -3.5421E-10 | 7.8718E-13 | -5.5703E-15 |
| 3 | 0 | -1.221E-04 | 5.2126E-07 | -1.453E-09 | 1.7965E-12 | 0 |
| 4 | 0.91838 | -1.1915E-04 | 6.0146E-07 | -1.9362E-09 | 3.6929E-12 | 0 |
| 21 | 0 | 4.0811E-05 | 2.934E-07 | 8.9338E-10 | 3.0453E-11 | 0 |
| 23 | 0 | 6.1229E-06 | -7.6025E-08 | -7.2438E-10 | 1.9471E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 24.02 | mm | 0.0961 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.17 | mm | 0.0767 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 33.75 | mm | 0.135 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 29.63 | mm | 0.119 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
