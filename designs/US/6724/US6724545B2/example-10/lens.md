# Camera lens of a single glass piece with a Fresnel face, 2.6 mm, f/2.5

- lens: US6724545B2/example-10
- source: US6724545B2
- example: Example 10 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.6
- f_number: 2.5
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny camera lens by Enplas for phones and video cameras, from the patent "Image pickup lens and
design method thereof". It is a single glass lens. The front is a strong asphere. The back is a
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
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5641 | air | stop |
| 2 | 2.903 | 3.6542 | 1.585 / 59.4 | element 1, asphere |
| 3 | -1.934 | 0 | 831.404 / -3.45 | Fresnel surface, diffractive layer, asphere |
| 4 | -1.9338214 | 1 | air | Fresnel surface, asphere |
| 5 | infinity | 1 | 1.518 / 64 | cover glass |
| 6 | infinity | -0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -10.53093 | 3.653708E-02 | -5.926449E-03 | -1.07763E-03 | 4.702053E-04 |
| 3 | -0.5487356 | 2.603218E-02 | -7.588997E-03 | 4.9266E-03 | -6.52541E-04 |
| 4 | -0.5491175 | 2.602291E-02 | -7.582574E-03 | 4.923072E-03 | -6.520399E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6 | mm | 0.05 | printed | Example 10 in text.md |
| bf | paraxial focus from the last surface |  | -0.267 | mm | 0.004 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffraction grooves are written the way of the patent: as a layer without thickness, index
  831.404, between two faces that differ very little.
- The patent prints the radii of both faces of the layer with only three decimals, which hides the
  power of the grooves: as printed the image would lie 0.08 mm too far. The radius of surface 4 is
  printed -1.934; -1.933821 was calculated from the printed image distance. It is within the
  rounding of the printed one. The focal length is then 2.599 mm and all rays along the axis meet
  sharply.
- The table of this example gives no Abbe number for the layer. -3.45 is the one named in the text
  and in examples 1 to 6.
- The last distance is negative in the patent: the image would lie inside the cover glass. In air
  behind the glass it cannot be reached; the glass must be moved or made thinner.
- The heading of the asphere table says "a_8" twice; the first is read as a_6, as in the other
  examples.
- Test of the Fresnel face: with a flat base the front face alone gives the printed Petzval sum
  (times the focal length).
- The table was read by an AI from the text of the patent and traced before it was taken.
