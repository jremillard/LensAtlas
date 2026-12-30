# Camera lens of a single plastic piece with a Fresnel face, 3.7 mm, f/2.8

- lens: US6724545B2/example-6
- source: US6724545B2
- example: Example 6 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.8
- half_field_deg: 33.8
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny camera lens by Enplas for phones and video cameras, from the patent "Image pickup lens and
design method thereof". It is a single plastic lens. The front is a strong asphere. The back is a
Fresnel face, flat but with the slopes of a curve, so it bends the light without curving the image.
Fine diffraction grooves on both faces correct the color error.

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
- Half field: 33.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 4.657 | 0 | 894.498 / -3.45 | diffractive layer, asphere |
| 3 | 4.657 | 4.2714 | 1.518 / 56 | element 1, asphere |
| 4 | -2.516 | 0 | 894.498 / -3.45 | Fresnel surface, diffractive layer, asphere |
| 5 | -2.5157808 | 1 | air | Fresnel surface, asphere |
| 6 | infinity | 1 | 1.5163 / 64 | cover glass |
| 7 | infinity | 0.8485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 11.60906 | -3.077417E-02 | 4.610394E-02 | -6.527001E-03 | -6.823957E-03 |
| 3 | 11.76908 | -3.098202E-02 | 4.608045E-02 | -6.820853E-03 | -6.630086E-03 |
| 4 | -1.235293 | -5.178718E-04 | 7.573794E-05 | 2.286737E-05 | 3.135998E-06 |
| 5 | -1.238337 | -5.42076E-04 | 7.619796E-05 | 2.300038E-05 | 3.119125E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.05 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 0.8485 | mm | 0.004 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffraction grooves are written the way of the patent: as a layer without thickness, index
  894.498, between two faces that differ very little.
- The patent prints the radii of both faces of the layer with only three decimals, which hides the
  power of the grooves: as printed the image would lie 0.21 mm too far. The radius of surface 5 is
  printed -2.516; -2.515781 was calculated from the printed image distance. It is within the
  rounding of the printed one. The focal length is then 3.651 mm and all rays along the axis meet
  sharply.
- Surface 2 has a second such layer. Its radii are printed alike and are kept, so the focal length
  is a little below the printed 3.7.
- The table was read by an AI from the text of the patent and traced before it was taken.
