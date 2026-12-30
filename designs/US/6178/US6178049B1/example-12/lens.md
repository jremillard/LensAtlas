# Zoom lens, 14 elements, 1 to 15.56 mm, f/1.45 to 2.35

- lens: US6178049B1/example-12
- source: US6178049B1
- example: Example 12, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 15.56
- f_number: 1.45 to 2.35
- half_field_deg: 27.95 to 1.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 1 to 15.56 mm at f/1.45 to 2.35, with a half field of 27.95 to
1.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 27.95 | 0.17 | 7.43 | 2.16 | 0.302386 |
| 2 | 7.87 | not given | not given | 6.17 | 1.43 | 1.22 | 1.241089 |
| 3 | 15.56 | 2.35 | 1.95 | 7.32 | 0.28 | 2.2 | 0.272263 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.744 | 0.34 | 1.84666 / 23.8 | element 1 |
| 2 | 8.08 | 1.04 | 1.603112 / 60.7 | element 2 |
| 3 | -52.675 | 0.04 | air |  |
| 4 | 6.788 | 0.65 | 1.712995 / 53.8 | element 3 |
| 5 | 16.145 | d5 | air |  |
| 6 | 11.275 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.652 | 0.69 | air |  |
| 8 | -4.456 | 0.14 | 1.882997 / 40.8 | element 5 |
| 9 | 23.809 | 0.11 | air |  |
| 10 | 3.944 | 0.5 | 1.84666 / 23.8 | element 6 |
| 11 | -6.752 | 0.01 | air |  |
| 12 | -6.014 | 0.12 | 1.774299 / 49.6 | element 7 |
| 13 | 22.181 | d13 | air |  |
| 14 | infinity | 0.35 | air | stop |
| 15 | -75.499 | 0.16 | 1.603112 / 60.7 | element 8 |
| 16 | 3.992 | 0.42 | air |  |
| 17 | -11.584 | 0.32 | 1.60342 / 38 | element 9 |
| 18 | -5.605 | 0.04 | air |  |
| 19 | 4.523 | 1.06 | 1.60342 / 38 | element 10 |
| 20 | -4.495 | 0.16 | 1.834807 / 42.7 | element 11 |
| 21 | -12.558 | d21 | air |  |
| 22 | 3.954 | 0.87 | 1.48749 / 70.2 | element 12 |
| 23 | -13.219 | 0.04 | air |  |
| 24 | 7.326 | 0.16 | 1.84666 / 23.8 | element 13 |
| 25 | 2.531 | 1.06 | 1.48749 / 70.2 | element 14 |
| 26 | -6.095 | 0.35 | air | asphere |
| 27 | infinity | 0.35 | 1.51633 / 64.2 |  |
| 28 | infinity | 0.53 | air |  |
| 29 | infinity | 0.14 | 1.55 / 60 |  |
| 30 | infinity | 0.28 | 1.52 / 69 |  |
| 31 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 32 | infinity | 0.1 | 1.55 / 60 |  |
| 33 | infinity | 0.14 | 1.51633 / 64.2 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 26 | -8.511 | 1.358E-03 | -3.565E-04 | 3.843E-04 | -4.533E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 7.87 | mm | 0.0315 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 15.56 | mm | 0.0622 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 7.81609). The
  patent means something else, or the number was misread.
- Misprint corrected: the radius of surface 4 is printed as 5.788 and taken as 6.788. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
