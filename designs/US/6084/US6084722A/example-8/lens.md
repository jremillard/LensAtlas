# Zoom lens, 11 elements, 1 to 16.26 mm, f/1.65 to 2.65

- lens: US6084722A/example-8
- source: US6084722A
- example: Example 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.26
- f_number: 1.65 to 2.65
- half_field_deg: 28.6 to 1.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type and image pickup
apparatus". It has 11 elements and 2 aspheric surfaces. The focal length is 1 to 16.26 mm at f/1.65
to 2.65, with a half field of 28.6 to 1.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.6 | 0.17 | 6.91 | 2.84 | 0.36 | 0.26016 |
| 2 | 7.45 | not given | not given | 5.71 | 1.37 | 1.81 | 1.4 | 0.253637 |
| 3 | 16.26 | 2.65 | 1.9 | 6.77 | 0.31 | 2.84 | 0.36 | 0.261007 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.762 | 0.31 | 1.84666 / 23.8 | element 1 |
| 2 | 7.082 | 1.02 | 1.603112 / 60.6 | element 2 |
| 3 | -73.397 | 0.04 | air |  |
| 4 | 6.358 | 0.58 | 1.719995 / 50.2 | element 3 |
| 5 | 16.698 | d5 | air |  |
| 6 | 8.119 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.46 | 0.69 | air |  |
| 8 | -3.981 | 0.15 | 1.804 / 46.6 | element 5 |
| 9 | 11.327 | 0.11 | air |  |
| 10 | 3.505 | 0.6 | 1.84666 / 23.8 | element 6 |
| 11 | -7.006 | 0.03 | air |  |
| 12 | -5.594 | 0.15 | 1.772499 / 49.6 | element 7 |
| 13 | 29.656 | d13 | air |  |
| 14 | infinity | 2.55 | air | stop |
| 15 | 7.82 | 0.64 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -51.413 | d16 | air |  |
| 17 | 10.287 | 0.55 | 1.583126 / 59.4 | element 9, asphere |
| 18 | -12.951 | 0.03 | air |  |
| 19 | 4.319 | 0.18 | 1.84666 / 23.8 | element 10 |
| 20 | 2.506 | 0.95 | 1.48749 / 70.2 | element 11 |
| 21 | -13.939 | d21 | air |  |
| 22 | infinity | 0.36 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.73 | air |  |
| 24 | infinity | 0.25 | 1.55 / 60 |  |
| 25 | infinity | 3.64 | 1.58913 / 61.2 |  |
| 26 | infinity | 0.44 | 1.52 / 64 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 5.08441 | -3.03317E-03 | 1.39008E-04 | -1.58091E-04 | 2.50754E-05 |
| 17 | 12.5182 | -1.33045E-03 | -3.15692E-04 | 1.46895E-04 | -2.60503E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 7.45 | mm | 0.0298 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 16.26 | mm | 0.065 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
