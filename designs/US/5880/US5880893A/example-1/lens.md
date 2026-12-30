# Two-lens disc objective, NA 0.85

- lens: US5880893A/example-1
- source: US5880893A
- example: Example 1
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5716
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.37172.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.01222 | 2.15 | 1.586422 | asphere |
| 2 | 7.36849 | 0 | air | asphere |
| 3 | 2 | 1.45 | 1.586422 | asphere |
| 4 | 4.06432 | 0.503893 | air | working distance, asphere |
| 5 | infinity | 0.1 | 1.581637 | disc, polycarbonate |

Materials are the index alone. The two lenses are BaCD5.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.515678 | 1.59585E-03 | 1.19665E-04 | 2.503E-05 | 3.25711E-07 |
| 2 | 2.998099 | 1.05826E-02 | -2.36471E-03 | 4.26412E-04 | -3.6653E-05 |
| 3 | -0.32804 | 8.83551E-03 | 3.13709E-03 | -6.16805E-04 | 5.87869E-04 |
| 4 | 10 | 3.06812E-02 | -4.68888E-02 | 1E-03 | 1E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5716 | mm | 0.0103 | printed | data of the example |

## Printed but not compared

- Tables of the third-order aberrations of every surface, and the curves of the plots. See
  [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
