# Coupling lens and objective for optical discs, example 2

- lens: US5475537A/example-2
- source: US5475537A
- example: Example 2, in text.md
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

- Object at a distance of 12.3962 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.088351.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.06 | 1.5 | 1.51072 |  |
| 2 | -16.177 | 12.5 | air |  |
| 3 | 2.285 | 2.75 | 1.50310 | asphere |
| 4 | -4.063 | 0.5 | air | asphere |
| 5 | infinity | 1.25 | 1.51072 | disc |
| 6 | infinity | 1.0982 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.77556 | 1.0037E-03 | -1.1849E-04 | 5.6963E-07 | -3.5681E-06 |
| 4 | -11.942 | 4.7219E-04 | -2.5421E-04 | -4.8989E-07 | 2.261E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.1667 |  | 0.0003334 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object and image distance: not printed. The object distance 12.3962 is where the magnification has
  the printed value -0.1667. With it the whole length from object to image is 31.99 mm (printed U =
  32 mm).
- Aperture: the printed numerical aperture on the disc side times the magnification.
- The flat plate of 1.25 mm is the disc. The table puts it close to the lens; the free distance is
  behind it, which gives the same picture.
- Printed focal length of the objective 3.410; the table gives 3.400. The length U and the sharp
  focus fit, so the table is right.
- Printed numerical aperture at the disc: 0.53.
- Stop: not given in the text. The front face of the objective is a choice.
- Printed focal lengths: coupling lens 45.7, objective 3.41 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
