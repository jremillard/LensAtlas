# Viewfinder, 0.44 times

- lens: US5594518A/finder-1
- source: US5594518A
- example: Finder 1 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 23.1
- wavelength_um: 0.5876
- reading: AI

## Description

A real-image viewfinder for a simple 35 mm camera. Two equal plastic lenses with one parabolic face
each make a small picture on the front face of the prism, where the field frame is; the prism turns
it upright and a plastic eye lens shows it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 23.1 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.6 | air | stop |
| 2 | 20.994 | 3.7 | 1.49108 / 57.6 | element 1 |
| 3 | -10.05 | 5.2 | air | asphere |
| 4 | 10.05 | 3.7 | 1.49108 / 57.6 | element 2, asphere |
| 5 | -20.994 | 3.2 | air |  |
| 6 | infinity | 33.3 | 1.58518 / 31.1 | field frame, element 3 |
| 7 | -25.286 | 0.3 | air |  |
| 8 | 23.635 | 2 | 1.49108 / 57.6 | element 4 |
| 9 | -199.138 | 15 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -1 |
| 4 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.44 |  | 0.006 | printed | Finder 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.438; the light reaches the eye with -1.01
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The patent prints -1.01 diopters for the light that leaves the finder.
- The two aspheric surfaces are parabolas, x = y²/(2r), so K = -1.
- The third number of the row "field frame" (33.3 mm, index 1.58518) is the prism that turns the
  picture upright, drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
