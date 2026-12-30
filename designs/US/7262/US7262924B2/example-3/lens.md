# Miniature camera lens, 2 elements, 5.86 mm, f/4

- lens: US7262924B2/example-3
- source: US7262924B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.86
- f_number: 4
- half_field_deg: 31.2
- wavelength_um: 0.4358
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 2 elements and 3 aspheric surfaces. The focal length is 5.86
mm at f/4, with a half field of 31.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | air | stop |
| 2 | 12.033 | 2 | 1.804 / 46.6 | element 1, asphere |
| 3 | -1.076 | 0.3 | 1.55324 / 39.8 | element 2, asphere |
| 4 | 4.304 | 1 | air | asphere |
| 5 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 6 | infinity | 3.250227 | air | to the image |

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -365.363 | 3.7443E-03 | -1.9647E-02 |
| 3 | -0.445291 | 2.95874E-02 | 5.22699E-03 |
| 4 | 1.05082 | -2.82523E-03 | 6.2457E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.86 | mm | 0.0234 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
