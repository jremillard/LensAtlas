# Lens for optical discs with rings for two disc types, light of order zero, 3 mm, NA 0.6

- lens: US5838496A/example-1-order-0
- source: US5838496A
- example: Example 1, zero order, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.00
- numerical_aperture: 0.6
- wavelength_um: 0.68
- reading: AI

## Description

An objective by Asahi Kogaku for a player of compact discs and of discs with a thinner cover layer.
Rings on the front face split the light: one half goes on as if the rings were not there and reads
the disc with 1.2 mm of cover, the other half is bent more and reads the disc with 0.6 mm. The file
has the first half.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 680 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Indices are at 680 nm, Abbe numbers at the d line.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.6.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.833 | 1.8 | 1.48849 / 57.4 | rings left out, base curve, asphere |
| 2 | -4.954 | 1.273 | air | asphere |
| 3 | infinity | 1.2 | 1.57834 / 29.9 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.57 | 9.132E-04 | 2.016E-04 | 2.111E-05 | -1.047E-05 |
| 2 | 0 | 2.479E-02 | -5.321E-03 | 8.272E-04 | -6.068E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.003 | printed | table 2, f0 |
| spot | largest distance of a ray from the axis on the data layer | rays along the axis up to height 1.8 on surface 1 | 0 | mm | 0.0005 | printed | the text says that the light converges on the data surface |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The base curve of the front face is SAG0 of table 3, the number of the ring is 0.
- The light meets within 0.0001 of the axis on the data layer up to the rim of the pupil. This
  proves all aspheric terms.
- The light of the first order: with the path of the printed ring equation (9), one wavelength for
  each ring, the focal length is 2.901, printed 2.90. Its picture behind the thinner disc is not
  sharp with the printed distance of 1.504, so this half is not in the file. Example 2 has the same
  lens with another depth of the rings.
- The table was read by an AI from the text of the patent and traced before it was taken.
