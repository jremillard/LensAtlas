# Optical disc lens or collimator, 4 elements, 3.79 mm, f/3.29

- lens: US7535659B2/example-2
- source: US7535659B2
- example: Example 2, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 3.29
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus and mobile terminal". It has 4 elements and one aspheric surface. The focal
length is 3.79 mm at f/3.29, with a half field of 3 degrees.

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
- Half field: 3.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.816 | 0.78 | 1.5318 / 56 | element 1, asphere |
| 2 | -3.121 | 0.1 | air |  |
| 3 | -6.808 | 0.5 | 1.583 / 30 | element 2 |
| 4 | 1.917 | 0.32 | air |  |
| 5 | 7.068 | 1.17 | 1.5318 / 56 | element 3 |
| 6 | -1.08 | 0.33 | air |  |
| 7 | -1.058 | 0.55 | 1.5318 / 56 | element 4 |
| 8 | 11.145 | 0.3 | air |  |
| 9 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.396726 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.27045 | -5.5276E-03 | -6.2413E-03 | -1.3652E-02 | 1.0309E-02 | -3.4207E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
