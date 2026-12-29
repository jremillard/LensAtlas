# Projection television lens, 85 mm, NA 0.385, four aspheric surfaces

- lens: US5016994A/figure-3
- source: US5016994A
- example: Table in the text (17) to (19), FIG. 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- numerical_aperture: 0.385
- wavelength_um: 0.545
- reading: AI

## Description

A lens that throws the picture of a small television tube on a screen, by Philips. Thin plastic
layers on the glass lenses in the middle give two more aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is that of green light, about 545 nm, see the notes. The patent prints no Abbe
  number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints curvatures, here changed to radii (1 / curvature). Its aspheres are z = a2 r² +
  a4 r⁴ + ... without a sphere term. So the radius is 1 / (2 a2) and K is -1, which gives exactly
  that shape.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 65.45.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.163852 | 10 | 1.49 | asphere |
| 2 | 112.448 | 21.9 | air |  |
| 3 | 109.89615 | 0.04 | 1.57 | asphere |
| 4 | 113.9212 | 33 | 1.592 |  |
| 5 | -51.28205 | 3.4 | 1.625 |  |
| 6 | -77.93017 | 0.17 | 1.57 |  |
| 7 | -74.272905 | 60.14 | air | asphere |
| 8 | -41.782264 | 3 | 1.49 | asphere |
| 9 | infinity | 2.420254 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | -1.09378E-06 | 5.38097E-10 | -8.52732E-13 | 3.51637E-16 | -7.05982E-20 |
| 3 | -1 | -2.89795E-07 | 5.86785E-10 | -5.2329E-13 | 2.18841E-16 | -3.30159E-20 |
| 7 | -1 | -8.48738E-08 | -4.0703E-11 | -1.34318E-14 | 3.54263E-18 | 2.84704E-21 |
| 8 | -1 | -2.90482E-06 | 3.57137E-10 | 1.72751E-13 | -3.19063E-16 | 6.10782E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints +0.289795E-6 for a4 of surface 3 and +0.290482E-5 for a4 of surface 8.
  Both must be negative. With the first one negative the path difference on the axis falls from 295
  to 5 wavelengths; no other single sign does that. With the second one negative the picture is flat
  to within 0.7 mm up to 26 degrees and its height is that of the other lens of the patent (41.9 and
  41.7 mm); with the plus sign it bends by 2.3 mm.
- Wavelength: not printed. The indices 1.592 (SK5) and 1.625 (F2) are those of green light, about
  545 nm, the color for which the text recommends the lens.
- Last thickness: calculated for a screen at infinity and air behind the lens. In the patent the
  last flat surface touches a cooling liquid and the face plate of the tube, whose thicknesses are
  not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
