# Viewfinder, 0.40 times

- lens: US5761553A/example-1
- source: US5761553A
- example: Numerical Example 1 in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Photographing device including viewfinder
optical system having lens with asymmetrical dimensions". It has 3 elements and 2 aspheric surfaces
and shows the scene 0.40 times as large as the bare eye sees it.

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
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.25 | 3 | 1.49171 / 57.4 | element 1 |
| 2 | 12.785 | 19.21 | air | asphere |
| 3 | 758.849 | 3 | 1.49171 / 57.4 | element 2 |
| 4 | 38.262 | 11.85 | air | half mirror |
| 5 | infinity | 3 | 1.49171 / 57.4 | mirror frame lines, element 3 |
| 6 | -23.202 | 16 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -2.82959E-05 | -2.37517E-07 |
| 6 | 0 | 3.62746E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| convergence | convergence of the light that leaves the finder | paraxial | 0 | 1/m | 1.3 | printed | text.md: a viewfinder of the Albada kind, the eye looks through it at distant objects |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.402; the light reaches the eye with -0.93
  diopters.
- A viewfinder of the Albada kind: surface 4 is a half mirror. It shows the eye the bright frame
  lines that lie on surface 5. The table has the way straight through.
- The patent prints no magnification. The lens is a finder that shows the scene 0.41 times as large
  as the bare eye.
- A half mirror of radius 38.262 shows the frame lines as if they stood 43 in front of the last
  lens, near its focus, so the eye sees them far away too.
- The table was read by an AI from the text of the patent and traced before it was taken.
