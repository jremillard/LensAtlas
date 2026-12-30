# Zoom lens, 13 elements, 4.42 to 137.17 mm, f/3.5 to 5.98

- lens: US9110275B2/example-7
- source: US9110275B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.42 to 137.17
- f_number: 3.5 to 5.98
- half_field_deg: 37.01 to 1.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-pickup apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 4.42 to 137.17 mm at f/3.5 to 5.98, with a
half field of 37.01 to 1.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.42 | 3.5 | 37.01 | 0.78 | 32.34 | 8.78 | 2.45 | 6.87 | 7.63 | 0.59261 |
| 2 | 13.91 | 5.1 | 15.57 | 15.26 | 13.95 | 1.02 | 9.31 | 7.93 | 9.66 | 0.583588 |
| 3 | 137.17 | 5.98 | 1.62 | 57.94 | 0.88 | 0.51 | 12.99 | 10.38 | 6.16 | 0.586306 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.783 | 1.3 | 1.8061 / 33.3 | element 1 |
| 2 | 44.621 | 4.67 | 1.497 / 81.5 | element 2 |
| 3 | -544.766 | 0.18 | air |  |
| 4 | 44.219 | 3.51 | 1.60311 / 60.6 | element 3 |
| 5 | 223.767 | d5 | air |  |
| 6 | 127.058 | 0.7 | 1.83481 / 42.7 | element 4 |
| 7 | 8.386 | 4.85 | air |  |
| 8 | -31.378 | 0.55 | 1.7725 / 49.6 | element 5 |
| 9 | 26.058 | 0.2 | air |  |
| 10 | 16.617 | 2.03 | 1.92286 / 18.9 | element 6 |
| 11 | 81.57 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.528 | 3.15 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -102.098 | 2.32 | air | asphere |
| 15 | 26.481 | 0.55 | 1.64769 / 33.8 | element 8 |
| 16 | 9.087 | 0.27 | air |  |
| 17 | 12.849 | 0.5 | 1.84666 / 23.9 | element 9 |
| 18 | 9.843 | 1.88 | 1.51633 / 61.1 | element 10 |
| 19 | -33.27 | d19 | air |  |
| 20 | -46.713 | 0.7 | 1.48749 / 70.2 | element 11 |
| 21 | 14.596 | d21 | air |  |
| 22 | 16.706 | 2.55 | 1.83481 / 42.7 | element 12 |
| 23 | -25.191 | 0.15 | 1.94595 / 18 | element 13 |
| 24 | -91.271 | d24 | air |  |
| 25 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.0379335 | -1.76663E-05 | 3.61683E-06 | 7.99749E-09 | 2.62605E-10 |
| 14 | 59.7919 | 1.73589E-04 | 6.21381E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.46 | mm | 0.006 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 13.91 | mm | 0.0556 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.46 | mm | 0.00696 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 137.17 | mm | 0.549 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.46 | mm | 0.0686 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 0.59261),
  `bf_2` (calculated 0.583588), `bf_3` (calculated 0.586306). The patent means something else, or
  the number was misread.
