# Optical disc lens or collimator, 4 elements, 3.952 mm, f/2.88

- lens: US6813099B2/example-4
- source: US6813099B2
- example: Example 4, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.952
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Corporation from the patent "Image pickup lens, image
pickup unit and portable terminal". It has 4 elements and 6 aspheric surfaces. The focal length is
3.952 mm at f/2.88.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.913 | 0.93 | 1.6968 / 55.5 | element 1 |
| 2 | 346.379 | 0.18 | air |  |
| 3 | -20.92 | 1.2 | 1.525 / 56 | element 2, asphere |
| 4 | -1.41 | 0.32 | air | asphere |
| 5 | -0.566 | 0.8 | 1.583 / 30 | element 3, asphere |
| 6 | -1.702 | 0.1 | air | asphere |
| 7 | 1.248 | 1.04 | 1.525 / 56 | element 4, asphere |
| 8 | 2.707 | 0.75 | air | asphere |
| 9 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.2 | air |  |
| 11 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 12 | infinity | 0.448438 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.00134157 | -1.15552E-02 | -9.72356E-02 | 1.64161E-01 | -1.69526E-01 | 5.93581E-02 |
| 4 | -3.6429 | -7.87313E-02 | -8.13418E-02 | 6.89382E-02 | -1.35061E-02 | -1.46313E-03 |
| 5 | -2.20465 | -1.19476E-01 | 1.02295E-01 | -4.96877E-02 | 3.0896E-02 | -8.23237E-03 |
| 6 | -1.11107 | 3.10033E-02 | 2.14144E-02 | -2.26865E-03 | -1.88014E-03 | 4.46605E-04 |
| 7 | -4.23704 | -8.16271E-04 | 1.75735E-03 | -1.91328E-03 | 4.88327E-04 | -5.69413E-05 |
| 8 | -0.814983 | -2.99336E-02 | 4.55187E-03 | -1.39696E-03 | 1.81788E-04 | -1.40282E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.952 | mm | 0.0158 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.437 | mm | 0.006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.448438). The
  patent means something else, or the number was misread.
