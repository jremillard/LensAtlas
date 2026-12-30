# Zoom lens, 13 elements, 28.686 to 78.598 mm, f/4 to 4.5

- lens: US4571031A/example-3
- source: US4571031A
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.686 to 78.598
- f_number: 4 to 4.5
- half_field_deg: 37.1 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide angle zoom objective". It has 13
elements and one aspheric surface. The focal length is 28.686 to 78.598 mm at f/4 to 4.5, with a
half field of 37.1 to 15.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d23 | d27 |
|---|---|---|---|---|---|---|
| 1 | 28.686 | 4 | 37.1 | 41.718 | 0.39 | 36.364254 |
| 2 | 55.472 | not given | not given | 10.184 | 4.605 | 50.678064 |
| 3 | 78.598 | 4.5 | 15.4 | 0.124 | 8.05 | 62.371382 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.451 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 23.418 | 9.99 | air |  |
| 3 | 97.864 | 3 | 1.49171 / 57.4 | element 2, asphere |
| 4 | 97.928 | 0.94 | air |  |
| 5 | 151.89 | 5.48 | 1.70154 / 41.2 | element 3 |
| 6 | -70.15 | 1.9 | air |  |
| 7 | -55.63 | 1.5 | 1.883 / 40.8 | element 4 |
| 8 | 45.974 | 1.93 | air |  |
| 9 | 40.995 | 3.41 | 1.84666 / 23.9 | element 5 |
| 10 | 128.056 | d10 | air |  |
| 11 | 66.503 | 2.29 | 1.804 / 46.6 | element 6 |
| 12 | -369.346 | 0.15 | air |  |
| 13 | 24.711 | 3.05 | 1.6968 / 55.5 | element 7 |
| 14 | 70.14 | 0.15 | air |  |
| 15 | 28.824 | 2.23 | 1.7725 / 49.6 | element 8 |
| 16 | 54.627 | 2 | air |  |
| 17 | infinity | 0.3 | air | stop |
| 18 | 288.438 | 5.02 | 1.84666 / 23.9 | element 9 |
| 19 | 16.957 | 6.27 | air |  |
| 20 | 82.983 | 2 | 1.58144 / 40.7 | element 10 |
| 21 | -43.021 | 0.15 | air |  |
| 22 | 47.792 | 1.34 | 1.49831 / 65 | element 11 |
| 23 | 137.602 | d23 | air |  |
| 24 | 1673.303 | 0.94 | 1.7725 / 49.6 | element 12 |
| 25 | 36.88 | 0.67 | air |  |
| 26 | 45.218 | 1.96 | 1.5927 / 35.3 | element 13 |
| 27 | 245.173 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.1509E-06 | 5.4967E-09 | -1.519E-11 | 3.8578E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.686 | mm | 0.115 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 55.472 | mm | 0.222 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 78.598 | mm | 0.314 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 7 is printed as 55.63 and taken as -55.63. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
