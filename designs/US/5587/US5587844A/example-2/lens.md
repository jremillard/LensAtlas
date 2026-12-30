# Albada viewfinder, example II, magnification 0.812

- lens: US5587844A/example-2
- source: US5587844A
- example: Example II, table II, in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder of two plastic lenses for a camera by Fuji Photo Optical, an inverted Galilean
telescope. In an Albada finder a half-transparent face of the front lens throws the picture of a
bright frame around the field into the eye; only the straight way of the light through both lenses
is listed here.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, the pupil of the eye, diameter 4.
- Half field: 14 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -399.369 | 2.2 | 1.492 / 57.6 | element 1 |
| 2 | 38.67 | 15 | air |  |
| 3 | infinity | 2.8 | 1.492 / 57.6 | element 2 |
| 4 | -47.774 | 15 | air |  |
| 5 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -9.0568 | 0 | -1.265000E-07 | 9.160000E-10 | -2.181000E-13 |
| 4 | 0 | 4.542000E-06 | -9.134000E-07 | 2.569000E-08 | -2.329000E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.812 |  | 0.018 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives 0.7961, 2 percent less than printed. The difference is the same in all three
  examples, so it comes from the way the patent counts the magnification (the picture seen at a
  distance of 1 m), not from the table.
- The light leaves with -0.98 dioptres in all three examples. The patent does not print this
  number.
- The K of the patent is 1 for a sphere; 1 is subtracted here.
- The aspheric coefficients are broken over two lines in the text; the powers of ten are put back
  to their numbers in the order of the columns.
- The aspheric table prints the curvature of surface 4 as -0.019637, copied from example I. The
  radius of -47.774 is right: with it the light leaves with the same -0.98 dioptres as in the
  other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
