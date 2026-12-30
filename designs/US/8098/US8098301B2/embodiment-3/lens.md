# Zoom lens, 8 elements, 4.64 to 13.22 mm, f/2.86 to 5.64

- lens: US8098301B2/embodiment-3
- source: US8098301B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.64 to 13.22
- f_number: 2.86 to 5.64
- half_field_deg: 32.3 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 8
elements and 6 aspheric surfaces. The focal length is 4.64 to 13.22 mm at f/2.86 to 5.64, with a
half field of 32.3 to 11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.64 | 2.86 | 32.3 | 1.69 | 8.35 | 3.68 | 1.46 |
| 2 | 7.83 | 3.97 | 19.35 | 3.37 | 3.52 | 7.21 | 1.09 |
| 3 | 13.22 | 5.64 | 11.8 | 1.35 | 0.65 | 12.18 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.55 | 1.847 / 23.8 | element 1 |
| 2 | 9.421 | 1.44 | air |  |
| 3 | infinity | 6.7 | 1.834 / 37.3 |  |
| 4 | infinity | 0.4 | air |  |
| 5 | 88.969 | 1.17 | 1.607 / 27 | element 2, asphere |
| 6 | -15.422 | d6 | air | asphere |
| 7 | -9.582 | 0.5 | 1.53 / 55.8 | element 3 |
| 8 | 6.819 | 1.22 | 1.607 / 27 | element 4 |
| 9 | 57.78 | d9 | air |  |
| 10 | 4.316 | 1.65 | 1.583 / 59.5 | element 5, asphere |
| 11 | -10.986 | 0.5 | air | asphere |
| 12 | 5.324 | 1.58 | 1.689 / 31.2 | element 6 |
| 13 | -4.609 | 0.6 | 1.847 / 23.8 | element 7 |
| 14 | 2.733 | d14 | air |  |
| 15 | -10.395 | 1.71 | 1.53 / 55.8 | element 8, asphere |
| 16 | -3.695 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.547E-04 | -3.376E-05 | 4.452E-06 | 0 |
| 6 | 0 | -5.511E-04 | -2.839E-05 | 4.804E-06 | -1.811E-08 |
| 10 | 0 | -1.376E-03 | 4.993E-05 | -1.543E-05 | -1.896E-08 |
| 11 | 0 | 6.461E-04 | 8.033E-05 | -2.555E-05 | 1.083E-06 |
| 15 | 0 | -2.554E-04 | 0 | 0 | 0 |
| 16 | 0 | 5.053E-03 | 5.839E-05 | -1.728E-05 | 1.842E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.64 | mm | 0.0186 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 7.83 | mm | 0.0313 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 13.22 | mm | 0.0529 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 13.1528). The
  patent means something else, or the number was misread.
