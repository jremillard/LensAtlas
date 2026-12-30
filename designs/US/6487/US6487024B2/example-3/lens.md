# Zoom lens, 8 elements, 29 to 95 mm, f/3.5 to 6

- lens: US6487024B2/example-3
- source: US6487024B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 95
- f_number: 3.5 to 6
- half_field_deg: 38.1 to 12.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and photographic device equipped
therewith". It has 8 elements and one aspheric surface. The focal length is 29 to 95 mm at f/3.5 to
6, with a half field of 38.1 to 12.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d15 | d16 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 38.1 | 54.91392 | 0.01434 | 47.84667 |
| 2 | 50 | not given | not given | 22.32771 | 7.57434 | 59.18667 |
| 3 | 95 | 6 | 12.8 | 1.01192 | 23.77434 | 83.48667 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 376.1814 | 2 | 1.796681 / 45.37 | element 1 |
| 2 | 24 | 0.2 | 1.55307 / 38.73 | element 2 |
| 3 | 18.3464 | 9.3 | air | asphere |
| 4 | 37.7291 | 5.7 | 1.805182 / 25.35 | element 3 |
| 5 | 103.4122 | d5 | air |  |
| 6 | 70.0936 | 3 | 1.620409 / 60.14 | element 4 |
| 7 | -109.7991 | 0.1 | air |  |
| 8 | 24.5279 | 6.3 | 1.620409 / 60.14 | element 5 |
| 9 | -85.4655 | 1.3 | 1.834 / 37.35 | element 6 |
| 10 | 59.347 | 2.3 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 2829.7941 | 11.3 | 1.80384 / 33.89 | element 7 |
| 13 | 20.2692 | 0.8 | air |  |
| 14 | 26.3631 | 4.8 | 1.531721 / 48.97 | element 8 |
| 15 | -38.6072 | d15 | air |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.5761 | -6.2039E-06 | -3.9451E-09 | -1.144E-11 | -9.3679E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15 | mm | 0.06 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 95 | mm | 0.38 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 47.8466). The
  patent means something else, or the number was misread.
