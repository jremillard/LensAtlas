# Zoom lens, 6 elements, 4.06 to 11.99 mm, f/2.85 to 4.8

- lens: US6191896B1/example-9
- source: US6191896B1
- example: Example 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.06 to 11.99
- f_number: 2.85 to 4.8
- half_field_deg: 38.25 to 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 2 aspheric surfaces. The focal length is 4.06 to 11.99 mm at f/2.85 to
4.8, with a half field of 38.25 to 14.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.06 | 2.85 | 38.25 | 10.11 | 2.8 | 3.16 | 0.941344 |
| 2 | 7.49 | not given | not given | 3.36 | 1.5 | 7.28 | 0.895064 |
| 3 | 11.99 | 4.8 | 14.95 | 0.8 | 0.8 | 12.09 | 0.822721 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -100 | 1 | 1.66532 / 55.4 | element 1, asphere |
| 2 | 8.505 | 1.15 | air |  |
| 3 | 15.821 | 1 | 1.860657 / 42 | element 2 |
| 4 | 4.875 | 0.7 | air |  |
| 5 | 5.661 | 2 | 1.847 / 23.8 | element 3 |
| 6 | 10 | d6 | air |  |
| 7 | 4.475 | 2.2 | 1.603112 / 60.7 | element 4 |
| 8 | -22.373 | 0.5 | air |  |
| 9 | infinity | 1.2 | air | stop |
| 10 | -4.034 | 1 | 1.847 / 23.8 | element 5 |
| 11 | -10.445 | d11 | air |  |
| 12 | 5.711 | 2.5 | 1.517277 / 69.6 | element 6 |
| 13 | -26 | d13 | air | asphere |
| 14 | infinity | 3 | 1.51633 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.34142E-04 | 7.67426E-06 | -2.56088E-07 | 2.79309E-09 |
| 13 | 0 | 2.78101E-03 | 2.02895E-04 | -2.75199E-05 | 1.78365E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.06 | mm | 0.0162 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 7.49 | mm | 0.03 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 11.99 | mm | 0.048 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 7.44805), `f_3`
  (calculated 11.8921). The patent means something else, or the number was misread.
