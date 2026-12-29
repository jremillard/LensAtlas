# Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 8

- lens: US5327290A/example-8
- source: US5327290A
- example: Example 8, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.6 to 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 4 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | not given | 10.766 | 11.022583 |
| 2 | 58.5 | 5.4 | not given | 5.804 | 27.51649 |
| 3 | 86.6 | 8 | not given | 2.495 | 51.735357 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.806 | 3.78 | 1.84666 / 23.82 | element 1, asphere |
| 2 | 30.499 | 3.925 | air | asphere |
| 3 | 48.115 | 4.276 | 1.5168 / 64.2 | element 2 |
| 4 | -13.09 | d4 | air | asphere |
| 5 | -184.203 | 3.814 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -66.941 | 6.076 | air |  |
| 7 | -11.248 | 1.044 | 1.7425 / 52.47 | element 4 |
| 8 | -51.612 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.05548 | -1.5559E-04 | -5.1681E-07 | -5.1738E-09 | 2.4615E-10 | -3.6511E-12 |
| 2 | -0.01455 | -1.1309E-04 | -6.6474E-08 | 4.3833E-09 | 2.5242E-11 | 9.0965E-14 |
| 4 | 0.219 | 4.5339E-05 | 1.583E-07 | 5.1464E-10 | 1.1085E-12 | -2.8678E-14 |
| 5 | -0.02323 | 5.173E-05 | -9.1612E-08 | 5.9152E-09 | -3.4323E-11 | 2.0409E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
