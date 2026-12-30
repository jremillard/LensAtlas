# Average eye with a spherical artificial lens of 22 diopters (CeeOn 911)

- lens: US6609793B2/example-2-start
- source: US6609793B2
- example: Table 4, in text.md
- type: eye with artificial lens
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An eye after cataract surgery, from Pharmacia. The cornea is the average of ten measured ones. The
artificial lens is a spherical, equally curved lens of silicone. It is the start for a better lens:
its spherical aberration adds to that of the cornea.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is as printed, without a color.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Aperture: 4 mm diameter at the stop.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.573 | 3.6 | 1.3375 | cornea (one surface), asphere |
| 2 | infinity | 0.9 | 1.3375 | pupil, stop |
| 3 | 11.043 | 1.14 | 1.4577 | artificial lens, front |
| 4 | -11.043 | 17.2097 | 1.336 | artificial lens, back; to the retina, vitreous |
| 5 | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K |
|---|---|
| 1 | -0.0784 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance from the last surface |  | 17.2097 | mm | 0.02 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of the cornea is printed as -0.0784, taken from work of Guirao and Artal.
- The table was read by an AI from the text of the patent and traced before it was taken.
