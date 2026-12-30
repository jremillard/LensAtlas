# Binocular magnifier for a small bright screen, 5 elements, f 32 mm

- lens: US3936152A/example-1
- source: US3936152A
- example: Example I in text.md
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

- Object at a distance of 7 from surface 1.
- Stop: surface 11, the pupil of the eye. For each eye it is shifted sideways by 12.5 mm from the
  axis.
- Aperture: 6 mm diameter at the stop.
- Field: object heights up to 9.
- Image plane: none, the light leaves the magnifier for the eye. The last thickness is the eye
  relief, reduced to air, and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.4 | 6.8 | 1.80518 / 25.43 | element 1, SF6 |
| 2 | -26.8 | 0.1 | air |  |
| 3 | 494 | 6.2 | 1.71300 / 53.83 | element 2, LaK8, asphere |
| 4 | -191.1 | 0.1 | air |  |
| 5 | 93.7 | 7.9 | 1.71300 / 53.83 | element 3, LaK8 |
| 6 | -755.3 | 10.7 | air |  |
| 7 | -154 | 12.4 | 1.71300 / 53.83 | element 4, LaK8 |
| 8 | -47.6 | 4.8 | air | asphere |
| 9 | -137.2 | 8.1 | 1.71300 / 53.83 | element 5, LaK8 |
| 10 | -52.3 | 40 | air | to the pupil of the eye, through the prisms, reduced to air, asphere |
| 11 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.0350869E-06 | -1.3712518E-08 | 2.2478209E-11 | -1.1904954E-14 |
| 8 | -1 | 1.5410828E-07 | -7.7980634E-10 | -8.2352009E-13 | 6.8468427E-16 |
| 10 | -1 | -5.6828165E-10 | 1.6465498E-09 | -9.6092972E-13 | 9.2018506E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32 | mm | 0.3 | printed | Example I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: focal length 32.26 mm, convergence at the eye -0.02 diopters. Traced from the eye,
  each pupil of 4 mm forms points smaller than about 0.05 mm on the whole screen, on the axis and
  12.5 mm beside it.
- The formula of the patent is p = h²/2r + c1 h⁴ + c2 h⁶ + ..., so the basic form is a parabola, K =
  -1.
- The two rhombic prisms are not described. The space behind the lens is their optical path, as if
  it were air.
- The claim prints the Abbe number 23.43 for the first glass; the table of glasses says 25.43, which
  is right for SF6.
- The table was read by an AI from the text of the patent and traced before it was taken.
