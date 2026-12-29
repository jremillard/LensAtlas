# Camera lens, 7 elements, 90 mm, f/4

- lens: US5303087A/example-2
- source: US5303087A
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90
- f_number: 4
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type lens". It has 7 elements
and 4 aspheric surfaces. The focal length is 90 mm at f/4, with a half field of 31.4 degrees.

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
- Half field: 31.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 203.27 | 5 | 1.71299 / 53.8 | element 1 |
| 2 | 59.45 | 65 | air |  |
| 3 | -139.45 | 5 | 1.80518 / 25.4 | element 2 |
| 4 | -84.91 | 43 | air |  |
| 5 | -146.29 | 3 | 1.49171 / 57.4 | element 3, asphere |
| 6 | -146.29 | 55 | air | asphere |
| 7 | -69.93 | 5 | 1.72825 / 28.5 | element 4 |
| 8 | 197.91 | 16 | 1.65844 / 50.9 | element 5 |
| 9 | -84.28 | 0.5 | air |  |
| 10 | 211.75 | 14 | 1.6968 / 55.5 | element 6 |
| 11 | -148.66 | 0.5 | air |  |
| 12 | -474.26 | 5 | 1.49171 / 57.4 | element 7, asphere |
| 13 | -474.26 | 183.337157 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.952E-06 | 6.801E-10 | 2.532E-12 |
| 6 | 0 | -1.718E-06 | 5.731E-10 | 2.545E-12 |
| 12 | 0 | 3.424E-06 | -1.292E-11 | 1.899E-16 |
| 13 | 0 | 3.659E-06 | 1.542E-10 | 3.078E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 186 | mm | 0.744 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 183.337). The
  patent means something else, or the number was misread.
