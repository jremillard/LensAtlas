# Plastic relay for endoscopes, magnification 1, NA 0.076

- lens: US5852511A/embodiment-3
- source: US5852511A
- example: Third embodiment, in text.md
- type: relay lens
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.076
- wavelength_um: 0.5876
- reading: AI

## Description

One relay stage for a stiff endoscope, by Olympus. It carries the picture on at the same size, with
four separate plastic half rods. All curved surfaces are aspheric and alike. From the patent
"Optical system for non-flexible endoscopes".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.116 from surface 1, in a medium 1.52566 / 56.28.
- Stop: surface 3.
- Numerical aperture at the object 0.076.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.966 | 36.768 | air | asphere |
| 2 | 22.966 | 9.116 | 1.52566 / 56.28 | asphere |
| 3 | infinity | 9.116 | 1.52566 / 56.28 | stop |
| 4 | -22.966 | 36.768 | air | asphere |
| 5 | 22.966 | 9.116 | 1.52566 / 56.28 | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -2.3156 |
| 2 | -2.3156 |
| 4 | -2.3156 |
| 5 | -2.3156 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.002 | printed | text: the stage is symmetrical |
| image_distance | distance of the picture behind the last surface |  | 9.116 | mm | 0.005 | printed | table, last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The asphere is printed as P = -1.3156. The formula of the patent then has 1 - P y²/r², so K = P -
  1 = -2.3156. The light comes to one point only with this meaning.
- The first picture lies on the flat end of the rod and the last one too, so object and image are in
  the plastic.
- The table was read by an AI from the text of the patent and traced before it was taken.
