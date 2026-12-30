# Zoom lens, 14 elements, 1 to 19.5 mm, f/1.65 to 3.69

- lens: US7187504B2/example-3
- source: US7187504B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.5
- f_number: 1.65 to 3.69
- half_field_deg: 28.75 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pick up apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 1 to 19.5 mm at
f/1.65 to 3.69, with a half field of 28.75 to 1.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.75 | 0.14 | 5.97 | 0.75 | 2.52 | 0.292605 |
| 2 | 9.82 | not given | not given | 5.23 | 0.81 | 2.6 | 0.73 | 0.292946 |
| 3 | 19.5 | 3.69 | 1.6 | 6.2 | 0.26 | 0.26 | 2.66 | 0.292373 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.932 | 0.29 | 1.84666 / 23.9 | element 1 |
| 2 | 6.622 | 0.15 | air |  |
| 3 | 7.398 | 0.9 | 1.43387 / 95.1 | element 2 |
| 4 | -27.686 | 0.05 | air |  |
| 5 | 5.289 | 0.72 | 1.603112 / 60.6 | element 3 |
| 6 | 19.119 | d6 | air |  |
| 7 | 48.055 | 0.15 | 2.0033 / 28.3 | element 4 |
| 8 | 1.43 | 0.46 | air |  |
| 9 | -2.922 | 0.15 | 1.772499 / 49.6 | element 5 |
| 10 | -29.708 | 0.05 | air |  |
| 11 | 3.28 | 0.76 | 1.84666 / 23.9 | element 6 |
| 12 | -2.028 | 0.12 | 1.834807 / 42.7 | element 7 |
| 13 | 16.076 | d13 | air |  |
| 14 | infinity | 0.32 | air | stop |
| 15 | 5.17 | 0.79 | 1.696797 / 55.5 | element 8, asphere |
| 16 | -5.998 | 0.05 | air |  |
| 17 | 25.369 | 0.17 | 1.846659 / 23.8 | element 9 |
| 18 | 2.546 | 1.1 | 1.696797 / 55.5 | element 10 |
| 19 | -4.534 | d19 | air |  |
| 20 | -4.579 | 0.15 | 1.603112 / 60.6 | element 11 |
| 21 | 1.525 | 0.49 | 1.84666 / 23.9 | element 12 |
| 22 | 2.939 | d22 | air |  |
| 23 | 2.32 | 0.15 | 1.84666 / 23.9 | element 13 |
| 24 | 1.184 | 1.23 | 1.583126 / 59.4 | element 14 |
| 25 | -2.18 | 0.24 | air | asphere |
| 26 | infinity | 0.9 | 1.51633 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0.578318 | -8.11169E-03 | -1.61157E-04 | 1.86577E-05 | 9.49501E-05 | -3.05828E-05 |
| 25 | -4.81606 | -4.11528E-02 | 1.01847E-01 | -5.1864E-02 | -1.17372E-01 | 1.00029E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 9.82 | mm | 0.0393 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 19.5 | mm | 0.078 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 19.5787). The
  patent means something else, or the number was misread.
