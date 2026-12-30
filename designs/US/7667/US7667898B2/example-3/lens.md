# Zoom projection lens, 10 elements, 9.8 to 14.7 mm, f/1.77 to 2

- lens: US7667898B2/example-3
- source: US7667898B2
- example: Example 3, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 9.8 to 14.7
- f_number: 1.77 to 2
- half_field_deg: 44.45 to 33.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Seiko Epson Corporation from the patent "Zoom lens and projector". It has
10 elements and 3 aspheric surfaces. The focal length is 9.8 to 14.7 mm at f/1.77 to 2, with a half
field of 44.45 to 33.25 degrees. The table gives 3 positions.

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
| 1 | 9.8 | 1.77 | 44.45 | 30.55 | 13.22 | 2 |
| 2 | not given | not given | not given | 12.29 | 14.69 | 8.8 |
| 3 | 14.7 | 2 | 33.25 | 2.04 | 15.54 | 14.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.236 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 21.563 | 4.64 | air |  |
| 3 | 26.468 | 3.5 | 1.525 / 56.7 | element 2, asphere |
| 4 | 17.645 | 11.59 | air | asphere |
| 5 | -110.701 | 1.3 | 1.7725 / 49.62 | element 3 |
| 6 | 25 | 4.2 | 1.80518 / 25.46 | element 4 |
| 7 | 34.378 | 10.23 | air |  |
| 8 | 61.813 | 4 | 1.84666 / 23.78 | element 5 |
| 9 | -308.85 | d9 | air |  |
| 10 | 45.962 | 3.04 | 1.834 / 37.35 | element 6 |
| 11 | -1120.646 | d11 | air |  |
| 12 | infinity | 9.03 | air | stop |
| 13 | -21.855 | 3.5 | 1.84666 / 23.78 | element 7 |
| 14 | 121.704 | 4.2 | 1.58913 / 61.25 | element 8 |
| 15 | -31.472 | 2.51 | air | asphere |
| 16 | 188.033 | 7.4 | 1.497 / 81.61 | element 9 |
| 17 | -20.153 | d17 | air |  |
| 18 | 41.358 | 4.2 | 1.48749 / 70.44 | element 10 |
| 19 | -191.688 | 5 | air |  |
| 20 | infinity | 27.6 | 1.5168 / 64.2 |  |
| 21 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.29378E-05 | -5.60851E-08 | 1.93182E-10 | -1.84428E-13 | 0 |
| 4 | -0.25 | 1.54285E-06 | -1.34652E-07 | 4.01388E-10 | -6.46708E-13 | -6.27281E-16 |
| 15 | 0 | 2.46775E-05 | 5.27706E-08 | 2.52924E-10 | -9.17664E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 14.7 | mm | 0.0588 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 14.633). The
  patent means something else, or the number was misread.
- The patent prints no focal length for position 2.
- This is a projector lens. The patent prints d0 = 2000 at all positions, the distance to the
  screen, and the image (the light valve) is then in focus at the printed distance.
