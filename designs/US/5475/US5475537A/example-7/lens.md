# Coupling lens and objective for optical discs, example 7

- lens: US5475537A/example-7
- source: US5475537A
- example: Example 7, in text.md
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.6
- wavelength_um: 0.78
- reading: AI

## Description

Two lenses by Konica that image a laser diode onto the layer of an optical disc: a simple round
coupling lens and an aspheric glass objective with a high aperture of 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.2127 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.12.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.539 | 1.2 | 1.51072 |  |
| 2 | -10.421 | 2.02 | air |  |
| 3 | 2.855 | 3.3 | 1.68468 | asphere |
| 4 | -6.641 | 0.1 | air | asphere |
| 5 | infinity | 1.25 | 1.51072 | disc |
| 6 | infinity | 1.4172 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.1638 | 2.5672E-03 | 1.2369E-06 | -2.8199E-06 | -6.2843E-07 |
| 4 | -19.703 | 3.8477E-03 | -9.9858E-04 | 1.1666E-04 | -6.2993E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.2 |  | 0.0004 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object and image distance: not printed. The object distance 16.2127 is where the magnification has
  the printed value -0.2. With it the whole length from object to image is 25.50 mm (printed U =
  25.5 mm).
- Aperture: the printed numerical aperture on the disc side times the magnification.
- The flat plate of 1.25 mm is the disc. The table puts it close to the lens; the free distance is
  behind it, which gives the same picture.
- Surface 4: the radius is printed as 6.641, its minus sign is lost. With -6.641 the focal length of
  the objective is 3.396 (printed 3.396) and the length U is 25.50 (printed 25.50); without it the
  light does not come together.
- Printed numerical aperture at the disc: 0.6.
- Stop: not given in the text. The front face of the objective is a choice.
- Printed focal lengths: coupling lens 101.37, objective 3.396 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
