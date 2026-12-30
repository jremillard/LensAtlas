# Focus error lens of a disc player, 1 element with a toric face, 34.5 mm

- lens: US5535058A/example-10
- source: US5535058A
- example: Example 10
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
| 1 | even asphere | 4.057 | 8 | 1.67293 | asphere |
| 2 | toroid | y: 1.050118, x: 0.985 | 7.1 | air | asphere |

Materials are the refractive index. No Abbe number is printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.338169 | -9.160915E-06 | -2.016442E-07 | -4.610659E-09 | -1.733891E-10 |
| 2 | -0.05173224 | -3.685024E-03 | -3.478071E-03 | -2.739039E-03 | -4.175221E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_mean | mean of the focal lengths in x and y | 2 / (1/f_x + 1/f_y) | 34.534 | mm | 0.104 | printed | text, Example 10, f_dt |
| wd_mean | mean of the image distances in x and y | 2 / (1/WD_x + 1/WD_y) | 7.1 | mm | 0.08 | printed | text, Example 10, WD |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the text calls it the diameter of the parallel bundle of light. The lens is made for
  light along the axis.
- Image plane: the mean of the two line foci.
- The two main planes have different foci: 40.68 mm focal length in x-z and 29.99 mm in y-z, with
  the images 8.414 and 6.203 mm behind the lens. The patent prints means of them: f = 2/(1/f1 +
  1/f2) = 34.534 mm (from the table 34.529) and in the same way a working distance of 7.1 mm (from
  the table 7.141).
- The printed curvature CVY = 0.9522743 /mm is that of the plane y-z.
- R1 and R2 are printed with three or four digits only, so the means differ by up to 0.6 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
