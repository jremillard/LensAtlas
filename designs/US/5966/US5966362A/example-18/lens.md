# Optical disc lens or collimator, 2 elements, 3.734 mm

- lens: US5966362A/example-18
- source: US5966362A
- example: Example 18, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.734
- numerical_aperture: 0.6
- half_field_deg: not given
- wavelength_um: 0.635
- reading: program

## Description

An optical disc lens or collimator by Konica Corporation from the patent "Optical system for
recording and reproducing for use in optical information recording medium". It has 2 elements and 4
aspheric surfaces. The focal length is 3.734 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.635 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.481. The patent prints the
  numerical aperture, 0.6, and no F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.844 | 2 | 1.4981 | element 1, asphere |
| 2 | -11.754 | 3 | air | asphere |
| 3 | 2.13 | 2.6 | 1.4981 | element 2, asphere |
| 4 | -8.053 | 1.57 | air | asphere |
| 5 | infinity | 0.6 | 1.58 |  |
| 6 | infinity | -0.622688 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.5249 | -1.6911E-05 | 4.6318E-05 | 2.8071E-06 | -2.1081E-06 |
| 2 | -1.90204 | 1.6006E-05 | -8.6971E-08 | -1.7393E-10 | -5.0593E-05 |
| 3 | -1.50617 | 8.7233E-04 | 8.861E-05 | 7.5084E-06 | -1.2282E-06 |
| 4 | -23.551 | 1.3184E-02 | -3.629E-03 | 6.2866E-04 | -4.9979E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.734 | mm | 0.0149 | printed | lens table of Example 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
