# Camera lens of a single plastic piece with a Fresnel face, 2.6 mm, f/2.5

- lens: US6724545B2/example-7
- source: US6724545B2
- example: Example 7 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.6
- f_number: 2.5
- half_field_deg: 34.4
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
- Half field: 34.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5255 | air | stop |
| 2 | 2.695 | 3.7092 | 1.527 / 56 | element 1, asphere |
| 3 | -1.796 | 0 | 831.404 / -3.45 | Fresnel surface, diffractive layer, asphere |
| 4 | -1.7957409 | 0.7 | air | Fresnel surface, asphere |
| 5 | infinity | 1 | 1.518 / 64 | cover glass |
| 6 | infinity | 0.0062 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -8.988205 | 3.322188E-02 | -7.376609E-04 | -3.817397E-03 | 5.485112E-04 |
| 3 | -0.5467891 | 2.617233E-02 | -7.559079E-03 | 4.930335E-03 | -6.51247E-04 |
| 4 | -0.5472168 | 2.617215E-02 | -7.560272E-03 | 4.92955E-03 | -6.511086E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6 | mm | 0.05 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 0.0062 | mm | 0.004 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffraction grooves are written the way of the patent: as a layer without thickness, index
  831.404, between two faces that differ very little.
- The patent prints the radii of both faces of the layer with only three decimals, which hides the
  power of the grooves: as printed the image would lie 0.14 mm too far. The radius of surface 4 is
  printed -1.796; -1.795741 was calculated from the printed image distance. It is within the
  rounding of the printed one. The focal length is then 2.600 mm and all rays along the axis meet
  sharply.
- The table of this example gives no Abbe number for the layer. -3.45 is the one named in the text
  and in examples 1 to 6.
- Test of the Fresnel face: with a flat base the front face alone gives the printed Petzval sum
  (times the focal length).
- The table was read by an AI from the text of the patent and traced before it was taken.
