# Camera lens of a single glass piece with a Fresnel face, 2.6 mm, f/2.5

- lens: US6724545B2/example-16
- source: US6724545B2
- example: Example 16 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.6
- f_number: 2.5
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny camera lens by Enplas for phones and video cameras, from the patent "Image pickup lens and
design method thereof". It is a single glass lens. The front is a strong asphere. The back is a
Fresnel face, flat but with the slopes of a curve, so it bends the light without curving the image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Fresnel surface: flat; light meets it in the vertex plane and is bent as if the surface had the
  slope of the printed curve at that height.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | air | stop |
| 2 | 2.659 | 3.4168 | 1.544 / 62.9 | element 1, asphere |
| 3 | -1.656 | 0.5 | air | Fresnel surface, asphere |
| 4 | infinity | 1 | 1.518 / 64 | cover glass |
| 5 | infinity | 0.2634 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -9.602284 | 4.139515E-02 | -7.479535E-03 | 0 | 0 |
| 3 | -0.9689892 | 3.136863E-03 | 1.172318E-02 | -3.317653E-03 | 5.36611E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6 | mm | 0.05 | printed | Example 16 in text.md |
| bf | paraxial focus from the last surface |  | 0.2634 | mm | 0.004 | printed | Example 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Test of the Fresnel face: with a flat base the front face alone gives the printed Petzval sum
  (times the focal length).
- The table was read by an AI from the text of the patent and traced before it was taken.
