# Zoom lens, 14 elements, 2.336 to 63.221 mm, f/1.89 to 3.69

- lens: US8441557B2/embodiment-3
- source: US8441557B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.336 to 63.221
- f_number: 1.89 to 3.69
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 14 elements
and 8 aspheric surfaces. The focal length is 2.336 to 63.221 mm at f/1.89 to 3.69. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 2.336 | 1.89 | not given | 0.72 | 22.595 | 7.164 | 2.098 |
| 2 | 12.152 | 2.55 | not given | 15.364 | 7.951 | 4.069 | 5.193 |
| 3 | 63.221 | 3.69 | not given | 22.515 | 0.8 | 7.198 | 2.064 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -82.587 | 0.9 | 1.923 / 20.88 | element 1 |
| 2 | 57.388 | 1.866 | air |  |
| 3 | 74.654 | 1.214 | 1.946 / 17.98 | element 2 |
| 4 | 76.747 | 3.081 | 1.618 / 63.4 | element 3 |
| 5 | -51.331 | 0.15 | air |  |
| 6 | 63.207 | 2.1 | 1.911 | element 4 |
| 7 | -143.149 | 0.15 | air |  |
| 8 | 21.458 | 2.034 | 1.62 / 60.34 | element 5 |
| 9 | 48.659 | d9 | air |  |
| 10 | 35.321 | 0.6 | 1.806 / 40.73 | element 6, asphere |
| 11 | 5.274 | 1.763 | air | asphere |
| 12 | -6.235 | 0.4 | 1.883 / 40.81 | element 7 |
| 13 | 10.683 | 1.372 | 1.946 / 17.98 | element 8 |
| 14 | -21.931 | d14 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | 17.73 | 2.406 | 1.583 / 59.46 | element 9, asphere |
| 17 | -27.21 | d17 | air | asphere |
| 18 | 9.916 | 1.392 | 1.694 / 53.2 | element 10, asphere |
| 19 | infinity | 0.451 | 1.923 / 20.88 | element 11 |
| 20 | 14.522 | 1.597 | 1.497 / 81.61 | element 12 |
| 21 | -11.065 | d21 | air |  |
| 22 | -58.554 | 1.496 | 1.729 / 54.04 | element 13 |
| 23 | 6.046 | 2.788 | air | asphere |
| 24 | 5.609 | 2.795 | 1.497 / 81.56 | element 14, asphere |
| 25 | -9.507 | 1.329 | air | asphere |
| 26 | infinity | 1.01 | 1.552 / 63.42 |  |
| 27 | infinity | 0.25 | air |  |
| 28 | infinity | 0.5 | 1.517 / 64.2 |  |
| 29 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.2E-03 | 1.35E-04 | -6.34E-06 | 1.29E-07 |
| 11 | 0 | -1.8E-03 | 1.47E-04 | -5.97E-06 | 2.29E-07 |
| 16 | 0 | -1.34E-04 | -4.5E-06 | 2.79E-07 | 0 |
| 17 | 0 | -9.29E-05 | -1.97E-06 | 2.68E-07 | 0 |
| 18 | 0 | -3.49E-04 | -1.66E-06 | 8.15E-08 | -2.3E-09 |
| 23 | 0 | -1.51E-04 | -2.19E-04 | 4.4E-05 | -2.97E-06 |
| 24 | 0 | 4.98E-04 | -1.96E-04 | 3.18E-05 | -9.23E-07 |
| 25 | 0 | 3.91E-03 | -3.21E-04 | 4.64E-05 | -1.02E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.336 | mm | 0.00934 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 12.152 | mm | 0.0486 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 63.221 | mm | 0.253 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 62.6382). The
  patent means something else, or the number was misread.
