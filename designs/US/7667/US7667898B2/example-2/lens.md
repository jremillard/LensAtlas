# Zoom projection lens, 10 elements, 9.8 to 14.7 mm, f/1.87 to 2.12

- lens: US7667898B2/example-2
- source: US7667898B2
- example: Example 2, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 9.8 to 14.7
- f_number: 1.87 to 2.12
- half_field_deg: 44.45 to 33.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Seiko Epson Corporation from the patent "Zoom lens and projector". It has
10 elements and 3 aspheric surfaces. The focal length is 9.8 to 14.7 mm at f/1.87 to 2.12, with a
half field of 44.45 to 33.25 degrees. The table gives 3 positions.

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
| 1 | 9.8 | 1.87 | 44.45 | 29.24 | 8.11 | 2 |
| 2 | not given | not given | not given | 12.05 | 11.6 | 9.21 |
| 3 | 14.7 | 2.12 | 33.25 | 2.1 | 13.43 | 15.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.694 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 20.683 | 4.51 | air |  |
| 3 | 28.277 | 3.5 | 1.525 / 56.7 | element 2, asphere |
| 4 | 18.851 | 9.95 | air | asphere |
| 5 | 575 | 8 | 1.84666 / 23.78 | element 3 |
| 6 | -27.987 | 1.3 | 1.7725 / 49.62 | element 4 |
| 7 | 32.291 | 10.57 | air |  |
| 8 | 51.018 | 4.83 | 1.60342 / 38.01 | element 5 |
| 9 | -228.638 | d9 | air |  |
| 10 | 40.049 | 3.36 | 1.56732 / 42.84 | element 6 |
| 11 | -227.153 | d11 | air |  |
| 12 | infinity | 14.61 | air | stop |
| 13 | -18.571 | 1.2 | 1.84666 / 23.78 | element 7 |
| 14 | -133.221 | 4 | 1.6935 / 53.34 | element 8 |
| 15 | -25.798 | 1.19 | air | asphere |
| 16 | -138.368 | 6.5 | 1.497 / 81.61 | element 9 |
| 17 | -19.451 | d17 | air |  |
| 18 | 29.262 | 5.12 | 1.497 / 81.61 | element 10 |
| 19 | 638.584 | 5 | air |  |
| 20 | infinity | 27.6 | 1.5168 / 64.2 |  |
| 21 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.32859E-05 | -8.11028E-08 | 1.41788E-10 | -1.0729E-13 | 0 |
| 4 | -0.25 | 2.34623E-05 | -1.30777E-07 | -3.14295E-12 | 2.80373E-13 | -8.04964E-16 |
| 15 | 0 | 1.65945E-05 | 2.54507E-08 | 1.74618E-10 | -4.8135E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 14.7 | mm | 0.0588 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 14.6288). The
  patent means something else, or the number was misread.
- The patent prints no focal length for position 2.
- This is a projector lens. The patent prints d0 = 2000 at all positions, the distance to the
  screen, and the image (the light valve) is then in focus at the printed distance.
