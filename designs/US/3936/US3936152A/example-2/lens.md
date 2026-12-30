# Binocular magnifier for a small bright screen, 5 elements, f 32 mm

- lens: US3936152A/example-2
- source: US3936152A
- example: Example II in text.md
- type: magnifier
- elements: 5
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

- Object at a distance of 8.3 from surface 1.
- Stop: surface 11, the pupil of the eye. For each eye it is shifted sideways by 12.5 mm from the
  axis.
- Aperture: 6 mm diameter at the stop.
- Field: object heights up to 9.
- Image plane: none, the light leaves the magnifier for the eye. The last thickness is the eye
  relief, reduced to air, and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.9 | 9.6 | 1.80518 / 25.43 | element 1, SF6 |
| 2 | -27.6 | 0.1 | air |  |
| 3 | 805.8 | 10 | 1.71300 / 53.83 | element 2, LaK8 |
| 4 | -54.6 | 2 | air |  |
| 5 | -2660.7 | 9 | 1.71300 / 53.83 | element 3, LaK8 |
| 6 | -427.8 | 8 | air |  |
| 7 | -54.6 | 8.9 | 1.71300 / 53.83 | element 4, LaK8 |
| 8 | -45.3 | 4.6 | air |  |
| 9 | -109 | 8.6 | 1.71300 / 53.83 | element 5, LaK8 |
| 10 | -48.3 | 40 | air | to the pupil of the eye, through the prisms, reduced to air, asphere |
| 11 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -1 | 5.7415848E-07 | 8.2395839E-10 | -1.5014718E-12 | 1.3082327E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32 | mm | 0.3 | printed | Example II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: focal length 32.13 mm, convergence at the eye -0.08 diopters. Traced from the eye,
  each pupil of 4 mm forms points smaller than about 0.05 mm on the whole screen, on the axis and
  12.5 mm beside it.
- The formula of the patent is p = h²/2r + c1 h⁴ + c2 h⁶ + ..., so the basic form is a parabola, K =
  -1.
- The two rhombic prisms are not described. The space behind the lens is their optical path, as if
  it were air.
- The table was read by an AI from the text of the patent and traced before it was taken.
