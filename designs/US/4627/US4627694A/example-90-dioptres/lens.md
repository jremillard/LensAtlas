# Hand-held lens for looking into the eye with a slit lamp, 90 dioptres, aspheric on both sides

- lens: US4627694A/example-90-dioptres
- source: US4627694A
- example: Example of 90 dioptres, in text.md
- type: indirect ophthalmoscopy lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A strong lens that a doctor holds in front of the eye to see the retina through a slit lamp
microscope. The pupil of the eye lies in the front focus, and the lens forms an upside-down image of
the retina behind it, in air. Both sides have the same aspheric shape, so it can be held either way
around.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index at the d line as printed for ophthalmic crown glass. The Abbe number is not
  printed; 58.6 is that of common spectacle crown glass.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 9.68 | air | stop, pupil of the eye |
| 2 | 11.6 | 7.71 | 1.523 / 58.6 | ophthalmic crown glass, asphere |
| 3 | -11.6 | 9.68 | air | asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 2 | -2.1025 | -1.31307E-04 | -1.53653E-05 | 5.047E-06 | -4.42296E-07 | 1.87113E-08 | -3.33355E-10 |
| 3 | -2.1025 | 1.31307E-04 | 1.53653E-05 | -5.047E-06 | 4.42296E-07 | -1.87113E-08 | 3.33355E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 9.68 | mm | 0.04 | printed | back focal distance |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the surface as y = (Ax + Bx²)^½ + C x^1.05 + D x², with x along the axis and A =
  23.2, B = 1.1025, C = 0.045. The apex radius is A/2 and the conic constant -(1 + B). The rest is
  written here as a power series in y, fitted by computer to 0.002 µm over the 20 mm diameter.
- Corrected misprint: D is printed as 5.000. With -0.005 the lens is 0.5 mm thick at its edge
  (diameter 20 mm), as the text says. With 5.000 the surface makes no sense at all.
- The field of 64 degrees is that of the 90 dioptre lens in table 2.
- Table 1 of the patent lists fourteen lenses of this kind from 60 to 130 dioptres, but without the
  shape of their surfaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
