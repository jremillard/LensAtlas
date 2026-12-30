# Camera lens of a single plastic piece with a Fresnel face, 2.6 mm, f/2.5

- lens: US6724545B2/example-14
- source: US6724545B2
- example: Example 14 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.6
- f_number: 2.5
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny camera lens by Enplas for phones and video cameras, from the patent "Image pickup lens and
design method thereof". It is a single plastic lens. The front is a strong asphere. The back is a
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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7191 | air | stop |
| 2 | 2.521 | 3.1344 | 1.527 / 56 | element 1, asphere |
| 3 | -1.715 | 0.5 | air | Fresnel surface, asphere |
| 4 | infinity | 1 | 1.518 / 64 | cover glass |
| 5 | infinity | 0.3253 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -8.954858 | 4.296668E-02 | -6.370016E-03 | 0 | 0 |
| 3 | -0.7497561 | 1.345057E-02 | 9.347825E-03 | -2.55251E-03 | 5.66026E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6 | mm | 0.05 | printed | Example 14 in text.md |
| bf | paraxial focus from the last surface |  | 0.3253 | mm | 0.004 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Test of the Fresnel face: with a flat base the front face alone gives the printed Petzval sum
  (times the focal length).
- The table was read by an AI from the text of the patent and traced before it was taken.
