# Projection television lens, 85 mm, NA 0.385, three aspheric surfaces

- lens: US5016994A/figure-4
- source: US5016994A
- example: Table in the text (22) to (24), FIG. 4, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- numerical_aperture: 0.385
- wavelength_um: 0.545
- reading: AI

## Description

A lens that throws the picture of a small television tube on a screen, by Philips. A thin plastic
layer on the glass pair in the middle gives a third aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is that of green light, about 545 nm, see the notes. The patent prints no Abbe
  number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints curvatures, here changed to radii (1 / curvature). Its aspheres are z = a2 r² +
  a4 r⁴ + ... without a sphere term. So the radius is 1 / (2 a2) and K is -1, which gives exactly
  that shape.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 65.45.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.60578 | 10 | 1.49 | asphere |
| 2 | 115.8749 | 21.08 | air |  |
| 3 | 98.09692 | 3 | 1.625 |  |
| 4 | 52.63158 | 33.4 | 1.592 |  |
| 5 | -82.64463 | 0.22 | 1.57 |  |
| 6 | -76.827102 | 60.93 | air | asphere |
| 7 | -43.047042 | 3 | 1.49 | asphere |
| 8 | infinity | 2.685584 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | -1.32602E-06 | 8.93281E-10 | -1.25369E-12 | 5.75593E-16 | -1.12343E-19 |
| 6 | -1 | 7.53203E-08 | -1.12248E-10 | 4.40464E-14 | -7.4077E-18 | 1.40561E-21 |
| 7 | -1 | -3.5874E-06 | 6.1317E-10 | 1.14572E-13 | -3.26357E-16 | 4.36284E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: not printed. The indices 1.592 (SK5) and 1.625 (F2) are those of green light, about
  545 nm, the color for which the text recommends the lens.
- Last thickness: calculated for a screen at infinity and air behind the lens. In the patent the
  last flat surface touches a cooling liquid and the face plate of the tube, whose thicknesses are
  not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
