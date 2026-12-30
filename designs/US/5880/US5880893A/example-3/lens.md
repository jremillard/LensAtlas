# Two-lens disc objective, NA 0.85

- lens: US5880893A/example-3
- source: US5880893A
- example: Example 3
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4137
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.10329.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.02761 | 1.76 | 1.739431 | asphere |
| 2 | 3.60629 | 0 | air | asphere |
| 3 | 2.25852 | 1.56 | 1.739431 | asphere |
| 4 | 6.29051 | 0.503269 | air | working distance, asphere |
| 5 | infinity | 0.1 | 1.581637 | disc, polycarbonate |

Materials are the index alone. The two lenses are LaF20.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.500452 | 2.38656E-03 | 5.20258E-04 | -4.04431E-05 | -5.05013E-06 |
| 2 | 1.7962 | 4.44639E-03 | -1.20931E-03 | -8.65357E-04 | 9.54777E-05 |
| 3 | -0.27498 | 5.70798E-03 | -2.29035E-03 | 3.14339E-03 | -8.49576E-04 |
| 4 | 0 | 6.36039E-02 | -5.63949E-02 | -3.08782E-02 | 3.09499E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4137 | mm | 0.00965 | printed | data of the example |

## Printed but not compared

- Tables of the third-order aberrations of every surface, and the curves of the plots. See
  [text.md](../text.md) and the PDF.

## Notes

- The patent prints D = 0.849576E-3 for the third surface. The sign is wrong: with a minus the path
  difference falls from 72 to 0.04 waves, and no other single number does this. The other two glass
  lenses of the patent have a minus there too.
- The table was read by an AI from the text of the patent and traced before it was taken.
