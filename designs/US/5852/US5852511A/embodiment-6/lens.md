# Plastic relay for endoscopes, magnification 1, NA 0.1307

- lens: US5852511A/embodiment-6
- source: US5852511A
- example: Sixth embodiment, in text.md
- type: relay lens
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1307
- wavelength_um: 0.5876
- reading: AI

## Description

One relay stage for a stiff endoscope, by Olympus. It carries the picture on at the same size, with
one plastic rod made of two halves. All curved surfaces are aspheric and alike. From the patent
"Optical system for non-flexible endoscopes".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.6253 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.1307.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.3675 | 33.3747 | 1.52566 / 56.28 | asphere |
| 2 | infinity | 33.3747 | 1.52566 / 56.28 | stop |
| 3 | -11.3675 | 21.6253 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -1.0607 |
| 3 | -1.0607 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.002 | printed | text: the stage is symmetrical |
| image_distance | distance of the picture behind the last surface |  | 21.6253 | mm | 0.005 | printed | table, last thickness |
| f | focal length |  | -934.172 | mm | 1 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The asphere is printed as P = -0.0607. The formula of the patent then has 1 - P y²/r², so K = P -
  1 = -1.0607. The light comes to one point only with this meaning.
- The table was read by an AI from the text of the patent and traced before it was taken.
