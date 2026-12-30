# Binocular magnifier for a small bright screen, 4 elements, f 32 mm

- lens: US3936152A/example-3
- source: US3936152A
- example: Example III in text.md
- type: magnifier
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifier by Carl Zeiss for looking with both eyes at the small screen of an image intensifier or
image converter. One wide lens system serves both eyes; two rhombic prisms behind it bring the two
light paths, 25 mm apart, to the distance of the eyes. The pupils of the eyes lie 40 mm behind the
lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10.4 from surface 1.
- Stop: surface 9, the pupil of the eye. For each eye it is shifted sideways by 12.5 mm from the
  axis.
- Aperture: 6 mm diameter at the stop.
- Field: object heights up to 9.
- Image plane: none, the light leaves the magnifier for the eye. The last thickness is the eye
  relief, reduced to air, and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -494 | 9.6 | 1.71300 / 53.83 | element 1, LaK8 |
| 2 | -53.8 | 0.1 | air |  |
| 3 | 50.8 | 15 | 1.71300 / 53.83 | element 2, LaK8, asphere |
| 4 | -112.2 | 7.8 | air |  |
| 5 | -75.5 | 10 | 1.71300 / 53.83 | element 3, LaK8 |
| 6 | -50.1 | 3.9 | air |  |
| 7 | -99.3 | 8.8 | 1.71300 / 53.83 | element 4, LaK8 |
| 8 | -48 | 40 | air | to the pupil of the eye, through the prisms, reduced to air, asphere |
| 9 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -3.075859E-06 | -2.39331E-09 | 5.0879675E-12 | -2.3529152E-15 |
| 8 | -1 | 1.6200846E-06 | 4.4770853E-09 | -8.5488883E-12 | 5.5044338E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32 | mm | 0.3 | printed | Example III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: focal length 32.07 mm, convergence at the eye -0.08 diopters. Traced from the eye,
  each pupil of 4 mm forms points smaller than about 0.05 mm on the whole screen, on the axis and
  12.5 mm beside it.
- The formula of the patent is p = h²/2r + c1 h⁴ + c2 h⁶ + ..., so the basic form is a parabola, K =
  -1.
- The two rhombic prisms are not described. The space behind the lens is their optical path, as if
  it were air.
- The table was read by an AI from the text of the patent and traced before it was taken.
