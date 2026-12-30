# Objective for optical discs, one lens, 1.765 mm, NA 0.85, 405 nm

- lens: US6512640B2/example-9
- source: US6512640B2
- example: Example 9 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.765
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

An objective by Konica for optical discs with a very large aperture and a thin cover layer (0.1 mm),
made of one lens with two aspheric faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.0005.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.17503 | 2.602 | 1.52523 / 59.5 | objective, asphere |
| 2 | -1.04152 | 0.357 | air | asphere |
| 3 | infinity | 0.1 | 1.6195 / 30 | cover layer of the disc |
| 4 | infinity | 0.0002198 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.682004 | 1.80213E-02 | 3.68416E-03 | 1.40365E-03 | 3.42876E-04 | -3.11534E-05 | 1.03341E-04 | 1.41728E-05 |
| 2 | -29.37378 | 2.97543E-01 | -4.23018E-01 | 2.95535E-01 | -8.2929E-02 | -2.52257E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: the wave error on the axis is 0.013 waves (rms) at the best focus; the patent prints 0.008.
- The table was read by an AI from the text of the patent and traced before it was taken.
