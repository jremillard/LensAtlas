# Artificial eye lens for far and near sight, behind the iris

- lens: US5019098A/example-10
- source: US5019098A
- example: Example 10, Tables T1 and T2, in text.md
- type: lens for the eye
- elements: 1
- surfaces: sphere, conic, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An artificial lens that replaces the clouded lens of an eye, shown in a model of the eye. By
Essilor. The front is shaped so that light through its middle comes from near objects and light
through its outer part from far ones; the brain picks the sharper picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image: surface 5, sphere with the radius -12.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.72 | 0.55 | 1.367 | front of the cornea, asphere |
| 2 | 6.5 | 3.05 | 1.337 | back of the cornea |
| 3 | 12.149 | 0.77 | 1.492 | implant, asphere |
| 4 | -12.5 | 19.571 | 1.336 |  |
| 5 | -12 |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.26 | 0 | 0 | 0 | 0 |
| 3 | -132.152 | -1.261559E-03 | 5.283329E-04 | -7.105776E-05 | 3.258733E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| near_addition | object proximity on the axis minus that of the outer part (1.5 to 2 mm from the axis) | object at infinity | -3.25 | diopter | 0.75 | printed | text.md: the near section meets the axis between -2.5 and -4 diopters |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that the implant sits behind the iris (posterior chamber), but not at which
  distance from the cornea. 3.05 mm behind the back of the cornea is chosen here; it is the place of
  the natural lens. Another place moves the focus for far and near alike.
- Outside a radius of 2.35 mm the front of the implant goes over into another curve (R3, X3, Y3 in
  Table T2), which is not in the table here.
- Object proximity from the ray trace (distance of the focus from the retina × 1.336 / f², with f =
  21.5 mm as in the patent): -5.73 diopters at 0 mm from the axis, -4.98 diopters at 0.5 mm from the
  axis, -3.47 diopters at 1 mm from the axis, -2.33 diopters at 1.5 mm from the axis, -1.93 diopters
  at 2 mm from the axis. The patent shifts this curve as a whole for each eye, by changing one of
  the round surfaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
