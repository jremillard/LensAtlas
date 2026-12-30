# Focus error lens of a disc player, 1 element with a toric face, 31.7 mm

- lens: US5535058A/example-4
- source: US5535058A
- example: Example 4
- type: laser lens
- elements: 1
- surfaces: even asphere, toroid
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.785
- reading: AI

## Description

A small thick lens in front of the light detector of a CD player. Its first face is a toroid, the
second is round. So the light has two line foci at different distances, and the shape of the spot on
the detector tells how far the disc is out of focus. The lens is short, because it works like a
telephoto lens. From the patent "Focus error detecting element and optical head using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Surface 1 is a toroid, with one radius for each direction: x: in the plane x-z, y: in the plane y-z. Its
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
| 1 | toroid | y: 2.816973, x: 2.8 | 3.5 | 1.78537 | asphere |
| 2 | even asphere | 1.43036 | 14.304 | air | asphere |

Materials are the refractive index. No Abbe number is printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0211854 | 3.929928E-06 | 2.777817E-05 | -1.397035E-05 | 3.117647E-06 |
| 2 | 0.4387882 | 1.415121E-02 | 1.974914E-02 | -1.327082E-02 | 4.74912E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_mean | mean of the focal lengths in x and y | 2 / (1/f_x + 1/f_y) | 31.667 | mm | 0.095 | printed | text, Example 4, f_dt |
| wd_mean | mean of the image distances in x and y | 2 / (1/WD_x + 1/WD_y) | 14.304 | mm | 0.02 | printed | text, Example 4, WD |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the text calls it the diameter of the parallel bundle of light. The lens is made for
  light along the axis.
- Image plane: the mean of the two line foci.
- The two main planes have different foci: 30.00 mm focal length in x-z and 33.53 mm in y-z, with
  the images 13.504 and 15.204 mm behind the lens. The patent prints means of them: f = 2/(1/f1 +
  1/f2) = 31.667 mm (from the table 31.667) and in the same way a working distance of 14.304 mm
  (from the table 14.304).
- The printed curvature CVY = 0.354991 /mm is that of the plane y-z.
- The table was read by an AI from the text of the patent and traced before it was taken.
