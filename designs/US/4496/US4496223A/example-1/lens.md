# Camera lens with a long-focus front part, 3 elements, 137 mm f/12

- lens: US4496223A/example-1
- source: US4496223A
- example: Example 1, tables II and III
- type: photographic lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 137.3
- f_number: 12
- wavelength_um: 0.5876
- reading: AI

## Description

The long-focus setting of an instant camera, by Polaroid. A single plastic lens of 103 mm takes
ordinary pictures. A flat front part of two lenses slides in front of it and makes the focal length
137 mm. The film stays where it is.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1784.83 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/12 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.59 | 8.76 | 1.4917 / 57.2 | acrylic |
| 2 | 88.41 | 6.72 | air | asphere |
| 3 | 61.39 | 1.03 | 1.592 / 30.8 | polystyrene, asphere |
| 4 | 15.45 | 4.12 | air |  |
| 5 | 18.8 | 3.16 | 1.4917 / 57.2 | rear lens, acrylic |
| 6 | 28.23 | 101.8948 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.19E-06 | -6.08E-09 | 7.81E-15 | 5.02E-21 | 0 |
| 3 | 0 | -3.55E-06 | -5.06E-09 | -1.11E-13 | -8.85E-20 | 0 |
| 6 | 0 | 4.72E-06 | 1.3E-08 | -7.29E-10 | 6.39E-12 | -2.13E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 137.3 | mm | 0.3 | printed | description |
| f_rear | focal length of the rear lens (surfaces 5 to 6) |  | 103.05 | mm | 0.2 | printed | description |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table II lost the minus signs of two terms of the last surface: it prints delta = 0.729E-9 and
  zeta = 0.213E-13. The text about the rear lens and table III have both with minus signs, as given
  here.
- Table III repeats the lens for a focal length of the rear lens of 1.
- The stop and the shutter lie behind the rear lens; the distance is not printed.
- The object distance is 17.32 focal lengths of the rear lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
