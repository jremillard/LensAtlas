# Magnifier with a diffractive surface, 2 elements, 16.0 mm

- lens: US5703721A/example-2
- source: US5703721A
- example: Example 2, Table 2
- type: eyepiece
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 10.33
- wavelength_um: 0.6018
- reading: AI

## Description

A small magnifier to look at a picture of 3.1 by 5 mm, such as a tiny display or an exposed film, by
Kodak. It has two plastic lenses. A diffractive pattern on one face takes away the color fringes,
which would otherwise need a third lens. The table runs from the eye to the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent gives the index for the sodium D line. The design wavelength of the pattern is 601.8
  nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … + C10 r¹⁰ in mm at the
  design wavelength of 601.8 nm, first order. A negative C2 focuses. The patent numbers the terms C1
  to C5.

## System

- Object at infinity.
- Stop: 35 in front of surface 1. This is the pupil of the eye.
- Entrance pupil diameter 6.
- Half field: 10.33 degrees.
- Image plane: the paraxial focus for an eye that looks at infinity, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.0288 | 6.25 | 1.59/30.9 | asphere |
| 2 | -138.6388 | 0.25 | air | diffractive |
| 3 | 24.9913 | 15.234 | 1.59/30.9 |  |
| 4 | 13.3863 | 2.496 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.0027E-05 | 9.8018E-08 | -1.5245E-09 | -1.9985E-12 |
| 4 | 0 | 1.0509E-03 | 1.4951E-04 | -1.6294E-05 | 9.8627E-07 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -2.683900e-03 | -6.073400e-06 | 2.513500e-07 | -2.400400e-09 | 7.482800e-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the picture point seen at the half field | half field 10.33 deg | 2.95 | mm | 0.05 | printed | semi-diagonal in Example 2, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the curvature 0.747032 for surface 4. The radius printed next to it, 13.3863 mm,
  needs 0.0747032: the decimal point is off by one place.
- Ray trace with the pattern: focal length 15.97 mm. For a pupil of 6 mm the spots are smaller than
  5 micrometers over the field, and the picture point at 10.33 degrees lies 2.94 mm from the axis.
- The patent puts a cover plate of 0.93 mm between lens and picture, 1.51 to 1.89 mm from the lens
  in example 2. The table here goes to the picture through air.
- Examples 1, 4 and 5 are left out: example 1 repeats numbers of another surface, and examples 4 and
  5 are not sharp as printed.
- **Corrected:** the calculated distance to the picture was 0.896 here. The light meets 2.496 behind the
  lens, and there the spots are as small as noted above. It fits the printed place of the cover
  plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The pupil of 6 mm is the one for which the patent draws its contrast curves, with an object 1500
  mm away.
