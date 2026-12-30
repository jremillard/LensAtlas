# Two-lens disc objective, NA 0.85

- lens: US5880893A/example-2
- source: US5880893A
- example: Example 2
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.3645
- numerical_aperture: 0.85
- wavelength_um: 0.65
- reading: AI

## Description

An objective for optical discs with a very thin cover of 0.1 mm. Two single lenses of glass with
four aspheric surfaces share the work, which makes the numerical aperture of 0.85 possible. Light
goes through the disc, which is part of the table. From Sony.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.01965.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2 | 1.72 | 1.689867 | asphere |
| 2 | 3.84433 | 0 | air | asphere |
| 3 | 2 | 1.44 | 1.689867 | asphere |
| 4 | 6.18477 | 0.559759 | air | working distance, asphere |
| 5 | infinity | 0.1 | 1.581637 | disc, polycarbonate |

Materials are the index alone. The two lenses are LaC13.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.511722 | 2.19692E-03 | 3.68856E-04 | -8.91366E-05 | -8.89615E-06 |
| 2 | 1.731246 | 4.52048E-03 | -2.04044E-03 | -9.27365E-04 | 1.87339E-04 |
| 3 | -0.247906 | 6.42644E-03 | -1.16692E-03 | 3.23202E-03 | -1.05916E-03 |
| 4 | 0 | 5.1672E-02 | -5.14334E-02 | -1.1982E-02 | 1.68253E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3645 | mm | 0.00946 | printed | data of the example |

## Printed but not compared

- Tables of the third-order aberrations of every surface, and the curves of the plots. See
  [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
