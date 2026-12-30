# Zoom projection lens, 9 elements, 9.8 to 14.7 mm, f/1.91 to 2.16

- lens: US7667898B2/example-4
- source: US7667898B2
- example: Example 4, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 9.8 to 14.7
- f_number: 1.91 to 2.16
- half_field_deg: 44.45 to 33.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Seiko Epson Corporation from the patent "Zoom lens and projector". It has
9 elements and 3 aspheric surfaces. The focal length is 9.8 to 14.7 mm at f/1.91 to 2.16, with a
half field of 44.45 to 33.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 9.8 | 1.91 | 44.45 | 38.4975 | 7.151 | 2 |
| 2 | not given | not given | not given | 20.7515 | 8.121 | 8.757 |
| 3 | 14.7 | 2.16 | 33.25 | 11.01 | 8.87 | 14.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.59 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 21.906 | 5.97 | air |  |
| 3 | 33.952 | 3.5 | 1.525 / 56.7 | element 2, asphere |
| 4 | 17.367 | 13.04 | air | asphere |
| 5 | -63.934 | 1.4 | 1.7725 / 49.62 | element 3 |
| 6 | 39.536 | 6.97 | air |  |
| 7 | 55.456 | 5.5 | 1.80518 / 25.46 | element 4 |
| 8 | -118.324 | d8 | air |  |
| 9 | 35.974 | 3.14 | 1.8061 / 33.27 | element 5 |
| 10 | 662.843 | d10 | air |  |
| 11 | infinity | 10.16 | air | stop |
| 12 | -24.364 | 3.5 | 1.84666 / 23.78 | element 6 |
| 13 | 53.801 | 4.2 | 1.58913 / 61.25 | element 7 |
| 14 | -38.784 | 2.53 | air | asphere |
| 15 | 180.219 | 7.4 | 1.497 / 81.61 | element 8 |
| 16 | -21.179 | d16 | air |  |
| 17 | 47.236 | 4.41 | 1.48749 / 70.44 | element 9 |
| 18 | -98.996 | 5 | air |  |
| 19 | infinity | 27.6 | 1.5168 / 64.2 |  |
| 20 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.24611E-05 | -5.20836E-08 | 1.04333E-10 | -3.10919E-14 | 0 |
| 4 | -0.25 | 1.16691E-05 | -5.42206E-08 | -3.43475E-10 | 1.85759E-12 | -3.66766E-15 |
| 14 | 0 | 2.43293E-05 | 2.68557E-08 | 2.36833E-10 | -1.00377E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.8 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 14.7 | mm | 0.0588 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 14.6259). The
  patent means something else, or the number was misread.
- The patent prints no focal length for position 2.
- This is a projector lens. The patent prints d0 = 2000 at all positions, the distance to the
  screen, and the image (the light valve) is then in focus at the printed distance.
