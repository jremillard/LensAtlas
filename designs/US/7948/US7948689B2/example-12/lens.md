# Optical disc lens or collimator, 2 elements, 2.856 mm, f/2.85

- lens: US7948689B2/example-12
- source: US7948689B2
- example: Example 12, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.856
- f_number: 2.85
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The
focal length is 2.856 mm at f/2.85, with a half field of 30.2 degrees.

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
- Half field: 30.205 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1232 | air | 2 in the patent |
| 2 | 0.9181 | 0.7015 | 1.58313 / 59.44 | 3 in the patent, element 1, asphere |
| 3 | 1.6817 | 0.5159 | air | 4 in the patent, asphere |
| 4 | -8.4659 | 1.2482 | 1.58313 / 59.44 | 5 in the patent, element 2, asphere |
| 5 | infinity | 0.1645 | air | 6 in the patent, asphere |
| 6 | infinity | 0.21 | 1.51633 / 64.14 | 7 in the patent |
| 7 | infinity | 0.354 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.75211 | -3.12854E-02 | 7.0636E-01 | -2.26249E+00 | 1.1225E+01 | -2.54535E+01 | 1.95012E+01 | 0 |
| 3 | -20.8537 | -9.40036E-03 | 7.83522E-01 | -1.67942E+00 | 9.44396E+00 | -2.261E+01 | 5.03032E+00 | 2.02874E+02 |
| 4 | -50 | -2.01914E-02 | -1.36749E-01 | -1.28693E+00 | 2.01103E+00 | 8.36091E+00 | -3.97735E+01 | 3.24045E+01 |
| 5 | 0 | 0 | 2.8071E-02 | -2.03254E-01 | 1.55952E-01 | -4.73225E-02 | -8.90531E-03 | 1.81231E-03 |

| surface | A16 | A18 | A20 |
|---|---|---|---|
| 2 | 0 | 0 | 0 |
| 3 | -4.06727E+02 | 0 | 0 |
| 4 | 3.19637E+01 | 0 | 0 |
| 5 | 6.36243E-03 | -3.17275E-03 | 3.92206E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.856 | mm | 0.0114 | printed | lens table of Example 12 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.657 | mm | 0.006 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.694754). The
  patent means something else, or the number was misread.
