# Eye with an artificial lens that corrects color with a diffractive surface

- lens: US6830332B2/example-1
- source: US6830332B2
- example: Table 2, in text.md
- type: eye with artificial lens
- elements: 2
- surfaces: sphere, even asphere, conic, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.55
- reading: AI

## Description

An eye after cataract surgery, designed at Advanced Medical Optics. The artificial lens of silicone
has an aspheric front face with a diffractive pattern on it. The asphere corrects the spherical
aberration of the cornea, the pattern the color error of the whole eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.55 µm. The patent also prints it for 0.45, 0.51 and 0.65 µm, see the
  notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.55 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: 5 mm diameter at the stop.
- Field: not given in the text.
- Image: surface 6, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.72 | 0.55 | 1.3774 | cornea, front, asphere |
| 2 | 6.5 | 3.05 | 1.3388 | cornea, back |
| 3 | infinity | 0.9 | 1.3388 | pupil, stop |
| 4 | 20.994 | 1.125 | 1.45962 | artificial lens, front, diffractive, asphere |
| 5 | -20.994 | 18.157 | 1.3374 | artificial lens, back; to the retina, vitreous |
| 6 | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.26 | 0 | 0 |
| 4 | -2 | -4.59E-04 | 4.1E-07 |

| surface | C2 |
|---|---|
| 4 | -4.125E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance from the last surface |  | 18.157 | mm | 0.02 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is printed as DF1 = -0.004125, the optical path added in mm per mm². It
  alone has a power of 8.25 diopters.
- Index at 0.55 / 0.45 / 0.65 / 0.51 µm: cornea 1.3774 / 1.3835 / 1.3742 / 1.379328, aqueous humor
  1.3388 / 1.3451 / 1.3356 / 1.340767, silicone 1.45962 / 1.48495 / 1.45447 / 1.46568, vitreous
  humor 1.3374 / 1.3434 / 1.3343 / 1.339286.
- The table was read by an AI from the text of the patent and traced before it was taken.
