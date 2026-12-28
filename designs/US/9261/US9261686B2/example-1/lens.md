# Zoom lens, 10 elements, 28.81 to 72.69 mm, f/3.55 to 5.75

- lens: US9261686B2/example-1
- source: US9261686B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.81 to 72.69
- f_number: 3.55 to 5.75
- half_field_deg: 36.9 to 16.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 10
elements and 6 aspheric surfaces. The focal length is 28.81 to 72.69 mm at f/3.55 to 5.75, with a
half field of 36.9 to 16.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 28.81 | 3.55 | 36.9 | 33.78 | 2.998 | 5.048 |
| 2 | 43.47 | 4.22 | 26.46 | 15.762 | 6.724 | 11.203 |
| 3 | 72.69 | 5.75 | 16.57 | 1.2 | 13.235 | 22.519 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.7524 | 1.5 | 1.8348 / 42.72 | element 1 |
| 2 | 19.0709 | 8.365 | air |  |
| 3 | -160.2378 | 1.5 | 1.8348 / 42.72 | element 2 |
| 4 | 77.2316 | 1.946 | air |  |
| 5 | 34.4849 | 2.295 | 1.9229 / 20.88 | element 3 |
| 6 | 60 | d6 | air |  |
| 7 | 24.064 | 4.207 | 1.6935 / 53.2 | element 4, asphere |
| 8 | -50.6135 | 4.141 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 84.9305 | 2.78 | 1.497 / 81.61 | element 5 |
| 11 | -24.0369 | 1 | 1.699 / 30.05 | element 6 |
| 12 | 22.2058 | 4.5 | air |  |
| 13 | -126.2352 | 2.041 | 1.6889 / 31.16 | element 7, asphere |
| 14 | -24.943 | 2 | air | asphere |
| 15 | 43.7447 | 1.815 | 1.4875 / 70.44 | element 8 |
| 16 | 466.9435 | d16 | air |  |
| 17 | -165.0805 | 0.8 | 1.8061 / 40.73 | element 9, asphere |
| 18 | 34.9636 | d18 | air | asphere |
| 19 | -59.1078 | 3.077 | 1.6034 / 38.01 | element 10 |
| 20 | -31.95 | 27.706 | air |  |
| 21 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -8.14565E-06 | -4.14593E-08 | 9.02976E-11 |
| 8 | 0 | 1.25581E-05 | -5.08445E-08 | 1.6934E-10 |
| 13 | 0 | -1.00687E-05 | -2.06031E-07 | 1.43491E-09 |
| 14 | 0 | -1.64112E-05 | -1.83252E-07 | 9.62419E-10 |
| 17 | 0 | 2.92968E-07 | 9.06442E-08 | -3.68272E-10 |
| 18 | 0 | 1.5258E-05 | 1.90241E-08 | -2.2408E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.81 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 43.47 | mm | 0.174 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 72.69 | mm | 0.291 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
