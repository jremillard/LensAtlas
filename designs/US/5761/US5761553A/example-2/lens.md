# Viewfinder for a camera with a separate finder, 0.41 times, example 2

- lens: US5761553A/example-2
- source: US5761553A
- example: Numerical Example 2, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon of three plastic lenses, an inverted Galilean telescope. The middle lens
carries the frame that shows the edge of the picture. The front lens is cut so that its upper and
lower halves have different heights, which leaves room for the shift of the frame in near
pictures. The table lists the full round lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7, the pupil of the eye, diameter 4.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.28 | 3.2 | 1.49171 / 57.4 | element 1 |
| 2 | 10.888 | 15.01 | air |  |
| 3 | -661.408 | 2.8 | 1.49171 / 57.4 | element 2 |
| 4 | 63.118 | 16 | air |  |
| 5 | infinity | 3 | 1.49171 / 57.4 | element 3 |
| 6 | -26.147 | 16 | air |  |
| 7 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.109270E-05 | -2.905520E-07 | -2.784460E-09 |
| 6 | 0 | 2.129960E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ray_height_1 | height at surface 1 of a ray | ray from the pupil of the eye, 3 mm from the axis on the same side, that has the height 7.54 at surface 2 | 9.1 | mm | 0.12 | printed | RI1 and RI2 in the example, text.md |
| ray_height_2 | height at surface 1 of a ray | ray from the pupil of the eye, 3 mm from the axis on the same side, that has the height 5.5 at surface 2 | 6.34 | mm | 0.12 | printed | RO1 and RO2 in the example, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4 is half transparent; it throws the picture of the frame, which lies on surface 5, into
  the eye. Only the straight way of the light is listed.
- The patent prints no magnification. The table gives {abs(g[0]):.3f} times, and the light leaves
  with {g[1]:.2f} dioptre. The printed heights of the rays at the front lens (RI, RO) follow for
  rays through the edge of a pupil of 6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
