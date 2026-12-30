# Coupling lens and objective for optical discs, example 6

- lens: US5475537A/example-6
- source: US5475537A
- example: Example 6, in text.md
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.1667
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

- Object at a distance of 19.852 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.088351.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.1 | 1.5 | 1.51072 |  |
| 2 | -13.002 | 2.1 | air |  |
| 3 | 2.3 | 2.75 | 1.50310 | asphere |
| 4 | -4.375 | 0.5 | air | asphere |
| 5 | infinity | 1.25 | 1.51072 | disc |
| 6 | infinity | 1.0438 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.79279 | 1.566E-03 | -2.0097E-05 | -7.5199E-06 | -2.5449E-06 |
| 4 | -12.121 | 2.9121E-03 | -1.0973E-03 | 1.7111E-04 | -1.221E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.1667 |  | 0.0003334 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object and image distance: not printed. The object distance 19.852 is where the magnification has
  the printed value -0.1667. With it the whole length from object to image is 29.00 mm (printed U =
  29 mm).
- Aperture: the printed numerical aperture on the disc side times the magnification.
- The flat plate of 1.25 mm is the disc. The table puts it close to the lens; the free distance is
  behind it, which gives the same picture.
- Printed numerical aperture at the disc: 0.53.
- Stop: not given in the text. The front face of the objective is a choice.
- Printed focal lengths: coupling lens 42.56, objective 3.476 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
