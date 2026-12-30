# Objective for optical discs, one lens, 1.765 mm, NA 0.85, 405 nm

- lens: US6512640B2/example-11
- source: US6512640B2
- example: Example 11 in text.md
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
| 1 | 1.15821 | 2.647 | 1.50716 / 81.6 | objective, asphere |
| 2 | -0.90947 | 0.346 | air | asphere |
| 3 | infinity | 0.1 | 1.6195 / 30 | cover layer of the disc |
| 4 | infinity | -0.0001857 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.661186 | 1.59215E-02 | 4.83822E-03 | -6.30221E-04 | 1.30734E-03 | -5.85454E-05 | -5.03797E-05 | 5.69157E-05 |
| 2 | -24.300945 | 2.96712E-01 | -4.1655E-01 | 2.89015E-01 | -8.07695E-02 | -2.52243E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: the wave error on the axis is 0.010 waves (rms) at the best focus; the patent prints 0.009.
- The table was read by an AI from the text of the patent and traced before it was taken.
