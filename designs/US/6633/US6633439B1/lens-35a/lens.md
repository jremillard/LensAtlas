# Aspheric solid immersion lens with a radius of 1 mm

- lens: US6633439B1/lens-35a
- source: US6633439B1
- example: Lens 35a, table 1 in text.md
- type: solid immersion lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.2048
- magnification: 0.546448
- wavelength_um: 0.65
- reading: AI

## Description

A half ball of high-index glass that almost touches a disc or a sample. The light from an objective
lens (NA 0.4) comes together inside the glass on its flat face, which makes the spot smaller by the
index. The round face is slightly aspheric, so that the lens may be less well centered than a plain
half ball.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is printed without a wavelength.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.4.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1 | 1 | 1.83 | solid immersion lens, asphere |
| 2 | infinity | 0 | 1.83 | flat face, image |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.077746 | 5.48846E-04 | 1.61355E-01 | -1.07828E+00 | 2.79763E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.546448 | 1 | 0.00219 | printed | index of the lens, 1/1.83 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is virtual: the light from the objective lens converges to a point 1 mm behind the
  round face, the middle of the flat face.
- The wavelength is not printed. 0.65 is only for tracing.
- Table 2 of the patent has four thicker lenses of this kind (31b to 34b). They are left out: with
  the printed terms they are not sharp (0.02 to 9 waves), one of them has a misprinted last term,
  and the thickness is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
