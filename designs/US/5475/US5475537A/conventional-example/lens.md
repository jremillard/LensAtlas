# Objective for optical discs, old form for comparison

- lens: US5475537A/conventional-example
- source: US5475537A
- example: Conventional example, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.53
- wavelength_um: 0.78
- reading: AI

## Description

A single plastic lens with two aspheric faces that images a laser diode straight onto the layer of
an optical disc. The patent uses it as the old example.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 23.1 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.106.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.755 | 3.25 | 1.50310 | asphere |
| 2 | -4.558 | 0.11 | air | asphere |
| 3 | infinity | 1.25 | 1.51072 | disc |
| 4 | infinity | 2.2908 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.86603 | 5.4749E-04 | -8.4538E-05 | 3.9328E-06 | -6.9265E-07 |
| 2 | -10.268 | -5.856E-04 | 7.5018E-05 | -1.5281E-05 | 7.5722E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.2 |  | 0.0004 | printed | table header |
| f | focal length |  | 4.01 | mm | 0.016 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object and image distance: not printed. The object distance 23.1 is where the magnification has
  the printed value -0.2. With it the whole length from object to image is 30.00 mm (printed U = 30
  mm).
- Aperture: the printed numerical aperture on the disc side times the magnification.
- The flat plate of 1.25 mm is the disc. The table puts it close to the lens; the free distance is
  behind it, which is the same for the light.
- Printed numerical aperture at the disc: 0.53.
- Stop: not given in the text. The front face of the objective is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
