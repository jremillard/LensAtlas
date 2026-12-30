# Zoom lens, 11 elements, 7.52 to 21.28 mm, f/2.47 to 3.13

- lens: US6353506B1/example-1
- source: US6353506B1
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.52 to 21.28
- f_number: 2.47 to 3.13
- half_field_deg: 33 to 12.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens and a camera using the zoom
lens". It has 11 elements and 3 aspheric surfaces. The focal length is 7.52 to 21.28 mm at f/2.47 to
3.13, with a half field of 33 to 12.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.52 | 2.47 | 33 | 1.4 | 12.06 | 4.587 | 5.233 | 1 | 3.306813 |
| 2 | 12.59 | not given | not given | 6.54 | 6.92 | 2.457 | 7.363 | 1 | 3.297862 |
| 3 | 21.28 | 3.13 | 12.3 | 11.68 | 1.78 | 1.148 | 8.672 | 1 | 3.269906 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.598 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 26.077 | 3.13 | 1.7725 / 49.62 | element 2 |
| 3 | 238.711 | 0.1 | air |  |
| 4 | 20.211 | 2.28 | 1.7725 / 49.62 | element 3 |
| 5 | 42.379 | d5 | air |  |
| 6 | 160.352 | 1 | 1.8061 / 40.73 | element 4, asphere |
| 7 | 6.109 | 2.91 | air |  |
| 8 | -13.555 | 0.8 | 1.60311 / 60.69 | element 5 |
| 9 | 8.21 | 4.12 | 1.834 / 37.34 | element 6 |
| 10 | -25.494 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 14.529 | 1.87 | 1.58913 / 61.25 | element 7, asphere |
| 13 | -28.49 | 0.31 | air |  |
| 14 | 8.088 | 2.73 | 1.62299 / 58.12 | element 8 |
| 15 | -42.85 | 0.11 | air |  |
| 16 | 34.251 | 0.8 | 1.76182 / 26.61 | element 9 |
| 17 | 5.327 | d17 | air |  |
| 18 | -9.842 | 0.8 | 1.69895 / 30.05 | element 10 |
| 19 | -19.759 | 0.1 | air |  |
| 20 | 15.226 | 3.63 | 1.58913 / 61.25 | element 11 |
| 21 | -12.401 | d21 | air | asphere |
| 22 | infinity | 3.332 | 1.5168 / 64.2 | filters as one block |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.08937E-05 | -1.32612E-06 | 2.14674E-08 | -1.7621E-10 |
| 12 | -6.55474 | 4.66801E-05 | -2.36439E-06 | -7.24382E-08 | 1.6126E-09 |
| 21 | -0.30272 | 2.44496E-04 | -2.97795E-06 | 7.52791E-08 | -9.97501E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.52 | mm | 0.0301 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 12.59 | mm | 0.0504 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 21.28 | mm | 0.0851 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space between the last lens and the filter is "arbitrary" in the table; 1 mm is used here.
- The text prints the half fields as "33.012.3": 33.0 and 12.3 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
