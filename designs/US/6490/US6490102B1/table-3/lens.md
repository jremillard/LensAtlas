# Camera lens with a diffractive surface, 3 elements, 34.02 mm, NA 0.089

- lens: US6490102B1/table-3
- source: US6490102B1
- example: Table 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 34.02
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by ? from the patent "Hybrid lens system". It has 3 elements and 1 aspheric surface.
The focal length is 34.02 mm, with a half field of 30.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the phase of the diffractive surface as 2π / WL × (C1 Y² + C2 Y⁴ + ...). So the
  printed C1, C2, C3 are light paths in mm; they are named C2, C4, C6 here.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 587.6 nm, first order. A negative C2 focuses.

## System

- Object at a distance of 2963.85 from surface 1.
- Stop: surface 7.
- Aperture: numerical aperture 0.089.
- Half field: 30.6 degrees.
- Image plane: the last thickness is the paraxial image of the object. The patent prints 28.3 mm for
  the best focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.3902 | 3.45 | 1.492 / 57.4 | element 1 |
| 2 | 23.2662 | 0.769 | air |  |
| 3 | -20.2089 | 0.7 | 1.492 / 57.4 | element 2, diffractive, asphere |
| 4 | 6.6084 | 1.38 | air |  |
| 5 | 13.0307 | 1.38 | 1.492 / 57.4 | element 3 |
| 6 | -16.5707 | 0.17 | air |  |
| 7 | infinity | 28.40017 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -7.561 | 1.5854E-04 | -5.0573E-06 | -6.1205E-08 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | -0.0021784 | 0.00013305 | -4.8233E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.02 | mm | 0.136 | printed | Table 3 in text.md |
| image | paraxial image of the object from the last surface |  | 28.3 | mm | 0.12 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture 0.089 is that at the image (f/5.6).
- The printed field of 30.6 degrees is entered as the half field, as the patent names it (HFOV).
- The table was read by an AI from the text of the patent and traced before it was taken.
