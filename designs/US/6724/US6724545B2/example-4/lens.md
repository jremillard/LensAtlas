# Camera lens of a single plastic piece with a Fresnel face, 3.7 mm, f/2.8

- lens: US6724545B2/example-4
- source: US6724545B2
- example: Example 4 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.8
- half_field_deg: 34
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
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1548 | air | stop |
| 2 | 4.852 | 4.1736 | 1.518 / 56 | element 1, asphere |
| 3 | -2.483 | 0 | 894.498 / -3.45 | Fresnel surface, diffractive layer, asphere |
| 4 | -2.4828403 | 1 | air | Fresnel surface, asphere |
| 5 | infinity | 1 | 1.5163 / 64 | cover glass |
| 6 | infinity | 0.9523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 14.31475 | -2.907101E-02 | 5.371395E-02 | -1.329815E-01 | 9.279416E-02 |
| 3 | -0.9932373 | 9.049265E-04 | 2.27239E-04 | 2.835733E-06 | 3.444509E-07 |
| 4 | -0.9925322 | 9.105759E-04 | 2.26984E-04 | 2.89154E-06 | 3.426274E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.05 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 0.9523 | mm | 0.004 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffraction grooves are written the way of the patent: as a layer without thickness, index
  894.498, between two faces that differ very little.
- The patent prints the radii of both faces of the layer with only three decimals, which hides the
  power of the grooves: as printed the image would lie 0.17 mm too far. The radius of surface 4 is
  printed -2.483; -2.48284 was calculated from the printed image distance. It is within the rounding
  of the printed one. The focal length is then 3.697 mm and all rays along the axis meet sharply.
- The table was read by an AI from the text of the patent and traced before it was taken.
