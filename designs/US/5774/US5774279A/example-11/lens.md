# Camera lens, 4 elements, 3.3 mm, f/2.5

- lens: US5774279A/example-11
- source: US5774279A
- example: Example 11, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.5
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 4
elements and 3 aspheric surfaces. The focal length is 3.3 mm at f/2.5, with a half field of 40.2
degrees.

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
- Half field: 40.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.594 | 1 | 1.492 / 57 | element 1, asphere |
| 2 | 3.047 | 5 | air |  |
| 3 | infinity | 1.7 | 1.492 / 57 |  |
| 4 | infinity | 4.3 | air |  |
| 5 | 3.521 | 2.5 | 1.497 / 81.6 | element 2 |
| 6 | -9.754 | 0.2 | air |  |
| 7 | 6.935 | 1.5 | 1.492 / 57 | element 3, asphere |
| 8 | -8.222 | 0.3 | air | asphere |
| 9 | -4.826 | 1 | 1.84666 / 23.8 | element 4 |
| 10 | 113.237 | 1 | air |  |
| 11 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 12 | infinity | 2.815713 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.9223E-04 | 1.08217E-05 | -5.42384E-07 | 1.81628E-08 |
| 7 | 0 | -5.66954E-03 | -9.08743E-04 | -6.77044E-05 | 0 |
| 8 | 0 | -1.57055E-03 | -9.92291E-04 | 1.497E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.06 | mm | 0.00824 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 2.81571). The
  patent means something else, or the number was misread.
