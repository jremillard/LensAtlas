# Projection television lens, 5 lenses, F/1, f = 86.4 mm

- lens: US4792217A/example-13
- source: US4792217A
- example: example 13, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.4
- f_number: 1.0
- half_field_deg: 31.5
- magnification: -0.1286
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projection television, by Pioneer. It throws the picture of a small, very bright
picture tube onto a large screen; a set has three of them, for red, green and blue. Five lenses. The
third lens, or one of the middle lenses, is of glass and carries most of the power. The others are
plastic with aspheric surfaces, chosen so that warmth does not shift the focus. The table runs from
the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 806.52 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.8 | 6.361 | 1.492 | asphere |
| 2 | 251.907 | 12.804 | air | asphere |
| 3 | -94.869 | 4.7 | 1.492 | asphere |
| 4 | -176.023 | 21.624 | air | asphere |
| 5 | 58.229 | 33.931 | 1.519 |  |
| 6 | -291.526 | 9.901 | air |  |
| 7 | 378.317 | 4.5 | 1.491 | asphere |
| 8 | 3028.661 | 41.479 | air | asphere |
| 9 | -48.766 | 3.2 | 1.624 |  |
| 10 | infinity | 4.5 | 1.433 | cooling liquid |
| 11 | infinity | 10.3 | 1.542 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.126 | -1.517E-06 | -6.855E-11 | 1.759E-13 | -3.102E-17 |
| 2 | 0 | -1.57E-06 | 1.679E-09 | -5.433E-13 | 8.809E-17 |
| 3 | 0 | 7.897E-06 | -2.863E-09 | 8.784E-13 | -1.438E-16 |
| 4 | 0 | 7.516E-06 | -4.235E-09 | 1.396E-12 | -2.203E-16 |
| 7 | 0 | -1.47E-06 | -3.265E-09 | 4.107E-13 | 9.514E-16 |
| 8 | 0 | -2.359E-07 | -2.546E-09 | 3.231E-13 | 9.907E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.4 | mm | 0.346 | printed | example 13 in text.md |
| magnification | magnification |  | -0.1286 |  | 0.000514 | printed | example 13 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.57 | printed | example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.44 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
