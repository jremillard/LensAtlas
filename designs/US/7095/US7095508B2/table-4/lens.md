# Concentric imaging system of an interferometric microscope, 1x, NA 0.97, 250 nm, silica

- lens: US7095508B2/table-4
- source: US7095508B2
- example: Table 4, in text.md
- type: inspection lens, mirrors and lenses
- elements: 3
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.25
- reading: AI

## Description

The first part of an interferometer that measures wafers. All surfaces have the same center, and the
object lies almost in it. The light goes out through the shells, comes back from the outer mirror
surface and forms an image of the same size in the same plane. With so few surfaces it works at the
very high aperture of 0.97, because rays from the center meet every surface straight.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive indices are at 250 nm, as printed: calcium fluoride 1.467297, fused silica 1.507446.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.97.
- Field: object heights up to 0.75.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 8.147 | 1.507446 | fused silica |
| 2 | sphere | -8.147 | 3.853 | air |  |
| 3 | sphere | -12 | 38 | 1.507446 | fused silica |
| 4 | sphere | -50 | -38 | mirror | mirror surface |
| 5 | sphere | -12 | -3.853 | air |  |
| 6 | sphere | -8.147 | -8.147 | 1.507446 | fused silica |
| 7 | sphere | infinity | 0 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| petzval | Petzval sum | absolute value, two passes | 0 | 1/mm | 0.0004 | printed | text, "the Petzval sum is zero" |
| na | numerical aperture at the image | ray with NA 0.97 at the object | 0.97 |  | 0.001 | printed | text, NA=0.970 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of the outer side of each shell. The center of all surfaces lies in
  the flat front surface, so the thicknesses are the differences of the radii.
- In the patent a beam splitter in the middle parts the ways to the mirror and back; it is left out
  here. The light passes the same shells twice.
- The Petzval sum calculated from the table is -0.000001 per mm.
- The text gives 40 nm for the ray errors in an object field of 1.5 mm. The largest error of a ray
  in the plane of the axis at the edge of that field is 122 nm in this model. The text of table 4 is
  cut off at this place.
- The object is just outside the flat surface, so the object distance is 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
