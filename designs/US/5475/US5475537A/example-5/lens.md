# Coupling lens and objective for optical discs, example 5

- lens: US5475537A/example-5
- source: US5475537A
- example: Example 5, in text.md
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.1666
- numerical_aperture: 0.53
- wavelength_um: 0.78
- reading: AI

## Description

Two lenses by Konica that image a laser diode onto the layer of an optical disc: a simple round
coupling lens near the laser, and a plastic lens with two aspheric faces. The coupling lens lets the
light of the laser in at a wider angle, while the objective works at a small magnification and so
stands heat and a wobbling disc better.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6.4631 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.088298.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.137 | 1.5 | 1.51072 |  |
| 2 | -11.649 | 16.3 | air |  |
| 3 | 2.12 | 2.55 | 1.50310 | asphere |
| 4 | -3.597 | 0.5 | air | asphere |
| 5 | infinity | 1.25 | 1.51072 | disc |
| 6 | infinity | 0.9491 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.83508 | 1.6268E-03 | -1.8039E-04 | -2.7708E-06 | -5.8152E-06 |
| 4 | -10.793 | 7.2427E-05 | -2.499E-04 | -5.2212E-06 | 3.3866E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.1666 |  | 0.0003332 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object and image distance: not printed. The object distance 6.4631 is where the magnification has
  the printed value -0.1666. With it the whole length from object to image is 29.51 mm (printed U =
  29.5 mm).
- Aperture: the printed numerical aperture on the disc side times the magnification.
- The flat plate of 1.25 mm is the disc. The table puts it close to the lens; the free distance is
  behind it, which gives the same picture.
- Printed numerical aperture at the disc: 0.53.
- Stop: not given in the text. The front face of the objective is a choice.
- Printed focal lengths: coupling lens 40.97, objective 3.116 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
