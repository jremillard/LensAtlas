# Focus error lens of a disc player, 1 element with a toric face, 31.2 mm

- lens: US5535058A/example-8
- source: US5535058A
- example: Example 8
- type: laser lens
- elements: 1
- surfaces: even asphere, toroid
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.785
- reading: AI

## Description

A small thick lens in front of the light detector of a CD player. Its first face is round, the
second is a toroid. So the light has two line foci at different distances, and the shape of the spot
on the detector tells how far the disc is out of focus. The lens is short, because it works like a
telephoto lens. From the patent "Focus error detecting element and optical head using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Surface 2 is a toroid, with one radius for each direction: x: in the plane x-z, y: in the plane y-z. Its
  curve in x-z, with the conic constant and the aspheric terms of the table, is turned about an axis parallel to x
  that lies at the radius y from the vertex.
- Refractive index is at 785 nm, the design wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 2.28 | 1.8 | 1.73786 | asphere |
| 2 | toroid | y: 1.674697, x: 1.6898 | 20.759 | air | asphere |

Materials are the refractive index. No Abbe number is printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.1929328 | -3.002341E-04 | -3.949699E-05 | 3.343833E-07 | -2.004097E-06 |
| 2 | 0.03640967 | -5.395745E-04 | -2.681155E-04 | 3.753713E-05 | -9.786757E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_mean | mean of the focal lengths in x and y | 2 / (1/f_x + 1/f_y) | 31.227 | mm | 0.094 | printed | text, Example 8, f_dt |
| wd_mean | mean of the image distances in x and y | 2 / (1/WD_x + 1/WD_y) | 20.759 | mm | 0.02 | printed | text, Example 8, WD |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the text calls it the diameter of the parallel bundle of light. The lens is made for
  light along the axis.
- Image plane: the mean of the two line foci.
- The two main planes have different foci: 30.00 mm focal length in x-z and 32.56 mm in y-z, with
  the images 19.945 and 21.645 mm behind the lens. The patent prints means of them: f = 2/(1/f1 +
  1/f2) = 31.227 mm (from the table 31.228) and in the same way a working distance of 20.759 mm
  (from the table 20.760).
- The printed curvature CVY = 0.5971229 /mm is that of the plane y-z.
- **Misprint corrected:** K of surface 1 is printed as -0.1929328 x 10^-3. Without the power of ten,
  as in the other examples, all rays along the axis meet within 0.003 mm; as printed they miss by 10
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
