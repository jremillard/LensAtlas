# Optical disc lens or collimator, 3 elements, 3.31 mm

- lens: US5173809A/example-5
- source: US5173809A
- example: Example 5, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.31
- numerical_aperture: 0.55
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective
lens system of optical information recording/reproducing apparatus". It has 3 elements and one
aspheric surface. The focal length is 3.31 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.641. The patent prints the
  numerical aperture, 0.55, and no F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.64 | 0.8 | 1.78565 | element 1 |
| 2 | 3.894 | 1.75 | 1.61139 | element 2 |
| 3 | -5 | 0.05 | air |  |
| 4 | 2.352 | 2.3 | 1.48479 | element 3 |
| 5 | -7.269 | 2.730928 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.7522 | 1.876E-03 | -1.244E-05 | 2.321E-05 | -7.525E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.31 | mm | 0.0132 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
