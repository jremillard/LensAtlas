# Zoom lens, 10 elements, 29 to 101 mm, f/3.6 to 5.9

- lens: US6487024B2/example-1
- source: US6487024B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101
- f_number: 3.6 to 5.9
- half_field_deg: 38.2 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and photographic device equipped
therewith". It has 10 elements and one aspheric surface. The focal length is 29 to 101 mm at f/3.6
to 5.9, with a half field of 38.2 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d17 | d18 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 38.2 | 55.05897 | 0.98883 | 44.81942 |
| 2 | 50 | not given | not given | 23.1969 | 6.53283 | 57.75542 |
| 3 | 101 | 5.9 | 12.05 | 0.97908 | 19.99683 | 89.17141 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.8307 | 2 | 1.794997 / 45.3 | element 1 |
| 2 | 23.6 | 0.5 | 1.55307 / 38.73 | element 2 |
| 3 | 18.8225 | 10.25 | air | asphere |
| 4 | 37.7566 | 5.5 | 1.84666 / 23.78 | element 3 |
| 5 | 80.1526 | d5 | air |  |
| 6 | 35.0421 | 4.2 | 1.518601 / 69.98 | element 4 |
| 7 | -383.9328 | 0.1 | air |  |
| 8 | 23.996 | 6.6 | 1.6968 / 55.52 | element 5 |
| 9 | -63.1701 | 1.1 | 1.834 / 37.17 | element 6 |
| 10 | 47.6092 | 4 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 69.9519 | 1.1 | 1.834 / 37.17 | element 7 |
| 13 | 14.2281 | 3.5 | 1.5168 / 64.1 | element 8 |
| 14 | 19.8785 | 0.8 | air |  |
| 15 | 26.6397 | 5 | 1.53172 / 48.87 | element 9 |
| 16 | -29.1126 | 1 | 1.6516 / 58.54 | element 10 |
| 17 | -58.3156 | d17 | air |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.3394 | -1.1789E-05 | -2.8627E-06 | -8.0588E-07 | 2.5291E-08 | 2.3042E-11 | -5.0596E-13 | 1.3243E-15 |

| surface | A14 |
|---|---|
| 3 | -1.4018E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17 | mm | 0.068 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 44.8197). The
  patent means something else, or the number was misread.
