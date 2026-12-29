# Camera lens, 4 elements, 2.7 mm, f/2.8

- lens: US5774279A/example-9
- source: US5774279A
- example: Example 9, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.7
- f_number: 2.8
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 4
elements and 3 aspheric surfaces. The focal length is 2.7 mm at f/2.8, with a half field of 40.5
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
- Half field: 40.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.429 | 1 | 1.492 / 57 | element 1 |
| 2 | 2.757 | 6.27 | air | asphere |
| 3 | infinity | 2 | 1.514 / 73 |  |
| 4 | infinity | 1 | 1.492 / 57 |  |
| 5 | infinity | 4.6 | air |  |
| 6 | 3.466 | 1.5 | 1.48749 / 70.2 | element 2 |
| 7 | -10.124 | 0.6 | air |  |
| 8 | 11.65 | 2.4 | 1.492 / 57 | element 3, asphere |
| 9 | -2.071 | 0.9 | 1.583 / 30 | element 4 |
| 10 | 14.5 | 1 | air | asphere |
| 11 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 12 | infinity | 2.381053 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.544931 | -6.9703E-04 | 1.04128E-03 | -1.7726E-04 | 1.86613E-05 | -5.77527E-07 |
| 8 | -2.34721 | -5.86974E-03 | -4.86581E-04 | -1.07838E-04 | 4.34738E-05 | -3.89722E-06 |
| 10 | -8.06334 | -1.21451E-04 | -2.64847E-03 | 1.2672E-03 | -3.13096E-04 | 3.11631E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| bf | paraxial focus from the last surface with power |  | 6.66 | mm | 0.0266 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 4.18105). The
  patent means something else, or the number was misread.
