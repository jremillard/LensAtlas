# Zoom projection lens, 10 elements, 10.5 to 15.75 mm, f/1.7 to 1.93

- lens: US7667898B2/example-1
- source: US7667898B2
- example: Example 1, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 10.5 to 15.75
- f_number: 1.7 to 1.93
- half_field_deg: 42.5 to 31.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Seiko Epson Corporation from the patent "Zoom lens and projector". It has
10 elements and 3 aspheric surfaces. The focal length is 10.5 to 15.75 mm at f/1.7 to 1.93, with a
half field of 42.5 to 31.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 10.5 | 1.7 | 42.5 | 29.54 | 13.63 | 2 |
| 2 | not given | not given | not given | 13.94 | 14.97 | 8.09 |
| 3 | 15.75 | 1.93 | 31.45 | 2.04 | 15.77 | 15.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.0534 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 21.5737 | 3.73 | air |  |
| 3 | 27.9932 | 3.5 | 1.525 / 56.7 | element 2, asphere |
| 4 | 17.4959 | 12.05 | air | asphere |
| 5 | -84.8693 | 5 | 1.80518 / 25.46 | element 3 |
| 6 | -36.5323 | 1.4 | 1.7725 / 49.62 | element 4 |
| 7 | 38.4181 | 7.73 | air |  |
| 8 | 58.1366 | 4.2 | 1.72825 / 28.32 | element 5 |
| 9 | -141.5899 | d9 | air |  |
| 10 | 43.7732 | 2.83 | 1.80611 / 40.73 | element 6 |
| 11 | -1599.2561 | d11 | air |  |
| 12 | infinity | 11.25 | air | stop |
| 13 | -19.8628 | 1.54 | 1.72825 / 28.32 | element 7 |
| 14 | 42.2431 | 5.5 | 1.58913 / 61.25 | element 8 |
| 15 | -32.9038 | 1.55 | air | asphere |
| 16 | 107.2589 | 7 | 1.497 / 81.61 | element 9 |
| 17 | -20.598 | d17 | air |  |
| 18 | 38.908 | 3.92 | 1.497 / 81.61 | element 10 |
| 19 | -1000 | 5 | air |  |
| 20 | infinity | 27.6 | 1.5168 / 64.2 |  |
| 21 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.40494E-05 | -6.59334E-08 | 1.4103E-10 | 0 | 0 |
| 4 | -0.25 | 1.82953E-05 | -1.34766E-07 | 9.16696E-11 | 9.86582E-13 | -2.90147E-15 |
| 15 | 0 | 2.01135E-05 | 5.09953E-08 | 7.01795E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 15.75 | mm | 0.063 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 15.6759). The
  patent means something else, or the number was misread.
- The patent prints no focal length for position 2.
- This is a projector lens. The patent prints d0 = 2000 at all positions, the distance to the
  screen, and the image (the light valve) is then in focus at the printed distance.
