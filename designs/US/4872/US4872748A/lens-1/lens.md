# Projection television lens, 85 mm, NA 0.35

- lens: US4872748A/lens-1
- source: US4872748A
- example: Table in the text (13) to (15), in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- numerical_aperture: 0.35
- wavelength_um: 0.545
- reading: AI

## Description

A lens that throws the picture of a small television tube on a screen, by Philips. It has two
plastic aspheric lenses and a cemented glass pair in the middle that does nearly all the bending, so
that heat hardly changes the focus.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 59.5.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.571218 | 10 | 1.49 | asphere |
| 2 | 87.36677 | 15.77 | air |  |
| 3 | 116.0766 | 3 | 1.625 |  |
| 4 | 52.63158 | 33.4 | 1.592 |  |
| 5 | -69.10372 | 63.03 | air |  |
| 6 | -46.56881 | 3 | 1.49 | asphere |
| 7 | infinity | 2.397031 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | -2.26045E-06 | 3.05348E-09 | -4.67834E-12 | 2.85971E-15 | -7.27729E-19 |
| 6 | -1 | -5.35898E-06 | 4.97709E-09 | -6.09099E-12 | 3.63103E-15 | -8.79444E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the description prints the aspheric term a8 of surface 1 as +0.467834E-11, claim 3 as
  -0.467834E-11. The claim is right: with it all rays meet within 1.2 mm, with the plus sign the
  outer rays miss the picture. For a4 of the same surface the description (-0.226045E-5) is right
  and the claim (+) is not, for the same reason.
- Wavelength: not printed. The indices 1.592 (SK5) and 1.625 (F2) are those of green light, about
  545 nm, the color for which the text recommends the lens.
- Last thickness: calculated for a screen at infinity and air behind the lens. In the patent the
  last flat surface touches a cooling liquid and the face plate of the tube, whose thicknesses are
  not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
