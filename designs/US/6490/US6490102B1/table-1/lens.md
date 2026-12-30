# Scanner lens with a diffractive surface, 3 elements, 27.7 mm, NA 0.0714

- lens: US6490102B1/table-1
- source: US6490102B1
- example: Table 1 in text.md
- type: scanner lens
- elements: 3
- surfaces: sphere, even asphere, conic, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 27.7
- half_field_deg: 18.62
- wavelength_um: 0.5876
- reading: AI

## Description

A scanner lens by ? from the patent "Hybrid lens system". It has 3 elements and 3 aspheric surfaces.
The focal length is 27.7 mm, with a half field of 18.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the phase of the diffractive surface as 2π / WL × (C1 Y² + C2 Y⁴ + ...). So the
  printed C1, C2, C3 are light paths in mm; they are named C2, C4, C6 here.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 587.6 nm, first order. A negative C2 focuses.

## System

- Object at a distance of 1e-06 from surface 1.
- Stop: surface 5.
- Aperture: numerical aperture 0.0714.
- Half field: 18.62 degrees.
- Image plane: the last thickness is the paraxial image of the object. The patent prints 1.275 mm
  for the best focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.517 / 64.2 | glass plate for the paper |
| 2 | infinity | 316.489 | air |  |
| 3 | 4.65 | 1.616 | 1.492 / 57.4 | element 1, asphere |
| 4 | 7.361 | 0.665 | air | diffractive, asphere |
| 5 | infinity | 0.996 | air | stop |
| 6 | -4.512 | 1 | 1.585 / 29.9 | element 2, asphere |
| 7 | -16.038 | 0.521 | air |  |
| 8 | -16.689 | 1.502 | 1.773 / 49.6 | element 3 |
| 9 | -6.853 | 26.224 | air |  |
| 10 | infinity | 0.7 | 1.517 / 64.2 | plate |
| 11 | infinity | 1.316326 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 1.5538 | 0 | 0 |
| 4 | 8.3749 | 0 | 0 |
| 6 | 0 | -1.0641E-03 | -1.1197E-04 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 |
|---|---|---|
| 4 | 7.5401E-05 | -4.3112E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.7 | mm | 0.111 | printed | Table 1 in text.md |
| image | paraxial image of the object from the last surface |  | 1.275 | mm | 0.05 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object lies on the glass plate, so its distance from surface 1 is zero (entered as 0.000001
  mm).
- The numerical aperture 0.0714 is that at the image (f/7).
- The table was read by an AI from the text of the patent and traced before it was taken.
