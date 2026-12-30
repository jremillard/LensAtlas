# Wide-angle lens, 4 elements, 0.243 mm, f/2.85

- lens: US12455436B2/example-11
- source: US12455436B2
- example: Example 11, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.243
- f_number: 2.85
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 0.243 mm at f/2.85, with
a half field of 55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0025 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4335 | 0.052 | 1.51 / 57.5 | element 1, asphere |
| 2 | infinity | 0.1 | 1.51633 / 64.1 |  |
| 3 | infinity | 0.01 | 1.51 / 57.5 | element 2 |
| 4 | 0.089 | 0.121 | air | asphere |
| 5 | 0.2059 | 0.044 | 1.61915 / 24.6 | element 3, asphere |
| 6 | infinity | 0.2 | 1.51633 / 64.1 |  |
| 7 | infinity | 0.12 | 1.51633 / 64.1 |  |
| 8 | infinity | 0.159 | 1.51 / 57.5 | element 4 |
| 9 | -0.1654 | 0.005 | air | asphere |
| 10 | infinity | 0.358 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.068202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.17175E+01 | -5.2221E-01 | 3.49034E+03 | -5.00091E+04 | 2.97516E+05 | -6.53848E+05 |
| 4 | -1.50748 | -1.05975E+01 | -3.66742E+03 | 1.22923E+05 | -1.68717E+06 | 9.0801E+06 | 0 |
| 5 | 0.159887 | -3.32148E+01 | -6.68936E+01 | -1.43281E+05 | 5.5737E+06 | -6.60322E+07 | 0 |
| 9 | -10.4828 | -1.9403E+02 | 1.88341E+04 | -1.32419E+06 | 6.02564E+07 | -1.52469E+09 | 1.60764E+10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.243 | mm | 0.006 | printed | lens table of Example 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.08 | mm | 0.006 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.068202). The
  patent means something else, or the number was misread.
