# Objective for optical discs, one lens, 1.765 mm, NA 0.85, 400 nm

- lens: US6512640B2/example-1
- source: US6512640B2
- example: Example 1 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.765
- numerical_aperture: 0.85
- wavelength_um: 0.4
- reading: AI

## Description

An objective by Konica for optical discs with a very large aperture and a thin cover layer (0.1 mm),
made of one lens with two aspheric faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 400 nm, as printed.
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
| 1 | 1.72078 | 3.15 | 1.85614 / 37 | objective, asphere |
| 2 | -1.92753 | 0.213 | air | asphere |
| 3 | infinity | 0.1 | 1.62158 / 30 | cover layer of the disc |
| 4 | infinity | 1.91e-05 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.319957 | -8.97201E-04 | -1.32966E-03 | 5.67005E-04 | -4.88314E-04 | 3.37127E-05 | 4.2669E-05 | -2.00712E-05 |
| 2 | -126.71803 | 4.46627E-01 | -3.7437E+00 | 1.2863E+01 | -1.76551E+01 | 2.52229E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A8 of surface 2 is 12.863 and A10 is -17.6551; the text has 0.128630E1 and
  -0.176551E1 (exponent 1 instead of 2). As printed the wave error is 7 waves; corrected it is
  0.009, as the patent says (0.010).
- Check: the wave error on the axis is 0.009 waves (rms) at the best focus; the patent prints 0.010.
- The table was read by an AI from the text of the patent and traced before it was taken.
