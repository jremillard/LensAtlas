# Camera lens of a single plastic piece with a Fresnel face, 3.5 mm, f/2.5

- lens: US6724545B2/example-3
- source: US6724545B2
- example: Example 3 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 2.5
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny camera lens by Enplas for phones and video cameras, from the patent "Image pickup lens and
design method thereof". It is a single plastic lens. The front is a strong asphere. The back is a
Fresnel face, flat but with the slopes of a curve, so it bends the light without curving the image.
Fine diffraction grooves on the same face correct the color error.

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
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 4.771 | 3.9 | 1.518 / 56 | element 1, asphere |
| 3 | -2.341 | 0 | 894.498 / -3.45 | Fresnel surface, diffractive layer, asphere |
| 4 | -2.3408484 | 1 | air | Fresnel surface, asphere |
| 5 | infinity | 1 | 1.5163 / 64 | cover glass |
| 6 | infinity | 0.8622 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 20.43376 | -3.957181E-02 | 5.313152E-02 | -1.398622E-01 | 8.238725E-02 |
| 3 | -0.9948575 | 8.813805E-04 | 2.175968E-04 | 6.522519E-07 | 6.956115E-08 |
| 4 | -0.9939222 | 8.903731E-04 | 2.172255E-04 | 7.494107E-07 | 6.502132E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.05 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.8622 | mm | 0.004 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffraction grooves are written the way of the patent: as a layer without thickness, index
  894.498, between two faces that differ very little.
- The patent prints the radii of both faces of the layer with only three decimals, which hides the
  power of the grooves: as printed the image would lie 0.17 mm too far. The radius of surface 4 is
  printed -2.341; -2.340848 was calculated from the printed image distance. It is within the
  rounding of the printed one. The focal length is then 3.497 mm and all rays along the axis meet
  sharply.
- The table was read by an AI from the text of the patent and traced before it was taken.
