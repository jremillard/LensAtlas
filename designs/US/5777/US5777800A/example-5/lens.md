# Zoom lens, 5 elements, 39.3 to 130.8 mm, f/4.5 to 10.3

- lens: US5777800A/example-5
- source: US5777800A
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 130.8
- f_number: 4.5 to 10.3
- half_field_deg: 28.2 to 9.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 5 elements and 5 aspheric
surfaces. The focal length is 39.3 to 130.8 mm at f/4.5 to 10.3, with a half field of 28.2 to 9.35
degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.3 | 4.5 | 28.2 | 18.86 | 7.882718 |
| 2 | 71 | 6.8 | 16.75 | 9.55 | 36.010797 |
| 3 | 130.8 | 10.3 | 9.35 | 4.3 | 88.881136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 69.444 | 1.2 | air |  |
| 3 | 21.126 | 2 | 1.583 / 30 | element 2, asphere |
| 4 | 20.389 | 5.16 | air | asphere |
| 5 | 175.758 | 6 | 1.51633 / 64.1 | element 3 |
| 6 | -13.342 | d6 | air | asphere |
| 7 | -81.117 | 4 | 1.497 / 56 | element 4, asphere |
| 8 | -28.07 | 4.68 | air | asphere |
| 9 | -12.468 | 1.5 | 1.713 / 53.9 | element 5 |
| 10 | -121.417 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.762874 | -5.02401E-05 | -1.26168E-06 | -6.80593E-09 | 0 | 0 |
| 4 | 0.738967 | 2.8299E-05 | -1.06145E-06 | 3.28344E-10 | 0 | 0 |
| 6 | -0.0646758 | 5.84131E-06 | -4.92749E-08 | -1.95099E-09 | 1.8714E-11 | 0 |
| 7 | 23.5393 | 3.76129E-05 | 8.77387E-08 | -4.55474E-09 | 5.92565E-11 | -2.13319E-13 |
| 8 | 1.4678 | -1.3561E-05 | 2.04168E-07 | -7.84493E-09 | 6.2748E-11 | -2.23734E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.4 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 71 | mm | 0.284 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.9 | mm | 0.144 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 130.8 | mm | 0.523 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.7 | mm | 0.359 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 7.88272),
  `bf_3` (calculated 88.8811). The patent means something else, or the number was misread.
