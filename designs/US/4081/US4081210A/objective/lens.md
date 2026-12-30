# Laser focusing objective, 4 elements, 100 mm, NA 0.41

- lens: US4081210A/objective
- source: US4081210A
- example: Table, in text.md
- type: objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- numerical_aperture: 0.41
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens of four single elements by Lietar. It focuses a parallel laser beam to a very small
spot, for writing data or for work on material.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 82.
- Half field: 1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.5 | 16.25 | 1.691/54.7 |  |
| 2 | 1004 | 21.25 | air |  |
| 3 | 60.87 | 16.25 | 1.691/54.7 |  |
| 4 | 202.5 | 2.35 | air |  |
| 5 | -4637 | 7.5 | 1.691/54.7 |  |
| 6 | 61.75 | 23.75 | air |  |
| 7 | 77.37 | 12.5 | 1.691/54.7 |  |
| 8 | -3584 | 39.55512 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 1.2 | printed | Table, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The description prints 4637 and 3584 for the radii 5 and 8, the claim prints them with a minus
  sign. The signs of the claim are used.
- The pupil is 2 × focal length × numerical aperture.
- The text speaks of a field of 2 degrees. It is read as the full angle.
- With the d-line index the table gives 101.0 mm. At 0.488 µm the index of this glass is about
  1.702, which gives 99.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
