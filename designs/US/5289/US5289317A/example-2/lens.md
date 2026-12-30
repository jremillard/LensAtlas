# Zoom lens, 11 elements, 36.26 to 133 mm, f/3.6 to 8.1

- lens: US5289317A/example-2
- source: US5289317A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.26 to 133
- f_number: 3.6 to 8.1
- half_field_deg: 30.8 to 9.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 11 elements and
one aspheric surface. The focal length is 36.26 to 133 mm at f/3.6 to 8.1, with a half field of 30.8
to 9.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d23 |
|---|---|---|---|---|---|---|
| 1 | 36.26 | 3.6 | 30.8 | 26.91 | 8.53 | 13.81725 |
| 2 | 76.19 | not given | not given | 9.2 | 3.85 | 41.59929 |
| 3 | 133 | 8.1 | 9.25 | 2.23 | 0.86 | 80.87202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.72 | 1.2 | 1.816 / 46.6 | element 1 |
| 2 | 31.48 | 4 | air |  |
| 3 | -163.89 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 44.88 | 0.15 | air |  |
| 5 | 19.2 | 3 | 1.64769 / 33.8 | element 3, asphere |
| 6 | 34.68 | d6 | air |  |
| 7 | 87.36 | 2.8 | 1.497 / 81.6 | element 4 |
| 8 | -34.28 | 0.15 | air |  |
| 9 | 33.44 | 1.8 | 1.497 / 81.6 | element 5 |
| 10 | 87.98 | 0.15 | air |  |
| 11 | 12.07 | 3 | 1.497 / 81.6 | element 6 |
| 12 | 25.37 | 3 | air |  |
| 13 | infinity | 0.8 | air | stop |
| 14 | -85.21 | 2 | 1.834 / 37.2 | element 7 |
| 15 | 14.01 | 0.61 | air |  |
| 16 | 21.22 | 2.6 | 1.56732 / 42.8 | element 8 |
| 17 | -29.97 | d17 | air |  |
| 18 | -25.51 | 2.7 | 1.64769 / 33.8 | element 9 |
| 19 | -14.95 | 2.87 | air |  |
| 20 | -14.06 | 1.2 | 1.804 / 46.6 | element 10 |
| 21 | -26.35 | 1.72 | air |  |
| 22 | -14.17 | 1.2 | 1.6968 / 55.5 | element 11 |
| 23 | -23.08 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.67165E-05 | -2.59916E-08 | -1.86464E-10 | 2.69112E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.26 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 76.19 | mm | 0.305 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 133 | mm | 0.532 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 133.607). The
  patent means something else, or the number was misread.
