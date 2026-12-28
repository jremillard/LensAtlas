# Zoom lens, 12 elements, 5.04 to 34.95 mm, f/4.12 to 6.4

- lens: US8351129B2/example-1
- source: US8351129B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.04 to 34.95
- f_number: 4.12 to 6.4
- half_field_deg: 41.86 to 6.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 12 elements and 6 aspheric surfaces. The focal length is 5.04 to
34.95 mm at f/4.12 to 6.4, with a half field of 41.86 to 6.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.04 | 4.12 | 41.86 | 0.32 | 7.69 | 6.4 | 3.79 | 3.2 |
| 2 | 13.18 | 5.18 | 15.97 | 4.47 | 3.54 | 2.88 | 8.42 | 2.1 |
| 3 | 34.95 | 6.4 | 6.14 | 7.71 | 0.3 | 0.5 | 8.96 | 3.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.846 | 0.6 | 1.82115 / 24.06 | element 1 |
| 2 | 12.929 | 1.9 | air | asphere |
| 3 | infinity | 8.4 | 1.883 / 40.76 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 166.189 | 1.48 | 1.497 / 81.61 | element 2 |
| 6 | -14.594 | 0.1 | air |  |
| 7 | 13.802 | 1.63 | 1.64 / 60.08 | element 3 |
| 8 | -32.35 | d8 | air |  |
| 9 | -24.439 | 0.5 | 1.8061 / 40.92 | element 4 |
| 10 | 4.9 | 1.2 | air | asphere |
| 11 | -13.172 | 0.5 | 1.7725 / 49.6 | element 5 |
| 12 | 8.464 | 1.07 | 1.92286 / 18.9 | element 6 |
| 13 | -180.485 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 6.794 | 0.94 | 1.6935 / 53.21 | element 7, asphere |
| 16 | 15.121 | d16 | air |  |
| 17 | 4.658 | 1.82 | 1.497 / 81.61 | element 8, asphere |
| 18 | -16.502 | 1.06 | air |  |
| 19 | 12.737 | 1.13 | 1.5927 / 35.31 | element 9 |
| 20 | -12.769 | 0.5 | 1.82115 / 24.06 | element 10 |
| 21 | 5.889 | d21 | air | asphere |
| 22 | -13.689 | 0.5 | 1.883 / 40.8 | element 11 |
| 23 | 38.683 | d23 | air |  |
| 24 | 12.178 | 2.75 | 1.52542 / 55.78 | element 12 |
| 25 | -7.338 | 0.3 | air | asphere |
| 26 | infinity | 1.55 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.487 | 1.24587E-04 | 0 | 0 | 0 |
| 10 | 0 | -8.51761E-04 | -1.93183E-05 | 0 | 0 |
| 15 | -1.001 | 2.68004E-05 | 0 | 0 | 0 |
| 17 | -0.3 | -2.65386E-04 | -1.1016E-05 | -9.76481E-07 | 0 |
| 21 | 0 | 2.95596E-03 | 1.4276E-04 | 1.01377E-05 | -3.45914E-07 |
| 25 | 0 | 9.47414E-04 | -1.34041E-05 | 3.2987E-07 | -1.0336E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.34 | mm | 0.006 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 13.18 | mm | 0.0527 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.34 | mm | 0.00659 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 34.95 | mm | 0.14 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.34 | mm | 0.0175 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08351129-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf_1` (calculated 0.297598), `bf_2`
  (calculated 0.256061), `f_3` (calculated 35.1087), `bf_3` (calculated 0.183227). A number in the
  table or the printed value may be misprinted, or it is rounded differently.
