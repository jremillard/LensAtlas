# Wide-angle zoom lens with a gradient along the axis, 28 to 48 mm, example 1

- lens: US4730906A/example-1
- source: US4730906A
- example: Example 1
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5682
- reading: AI

## Description

A fast wide-angle zoom lens for a 35 mm camera with a negative front group and a positive rear
group. The last lens is graded along the axis: its index grows by 0.03 toward the image, which
corrects the spherical aberration at the long end. From Asahi (Pentax).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5682, 0.6471 and 0.488 um. The main one is 0.5682 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d13 | d27 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.25 | 38.3 | 18.36 | 11.64 | 37.4356 |
| 2 | 35 | 2.55 | 32.3 | 12.41 | 6.22 | 42.1086 |
| 3 | 48 | 2.9 | 24.2 | 2.93 | 1.39 | 51.9062 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.755 | 3.11 | 1.73654 | index 1.73106 at 0.6471 um, 1.74504 at 0.488 um |
| 2 | 921.764 | 0.2 | air |  |
| 3 | 106.3 | 1.2 | 1.83633 | index 1.82814 at 0.6471 um, 1.84942 at 0.488 um |
| 4 | 25.97 | 3.31 | air |  |
| 5 | 38.754 | 1.5 | 1.83633 | index 1.82814 at 0.6471 um, 1.84942 at 0.488 um |
| 6 | 27.45 | 5.54 | air |  |
| 7 | 317.405 | 2.58 | 1.72539 | index 1.71847 at 0.6471 um, 1.73655 at 0.488 um |
| 8 | -200 | 1.8 | air |  |
| 9 | -87.61 | 1.2 | 1.63975 | index 1.63646 at 0.6471 um, 1.64638 at 0.488 um |
| 10 | 71.8 | 0.2 | air |  |
| 11 | 39.01 | 4.24 | 1.80843 | index 1.79712 at 0.6471 um, 1.82717 at 0.488 um |
| 12 | 232.266 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -254.587 | 3.57 | 1.83685 | index 1.82965 at 0.6471 um, 1.84818 at 0.488 um |
| 15 | -33.124 | 1.15 | 1.85029 | index 1.83768 at 0.6471 um, 1.87133 at 0.488 um |
| 16 | -70.68 | 0.2 | air |  |
| 17 | 110 | 2.46 | 1.80580 | index 1.79941 at 0.6471 um, 1.81578 at 0.488 um |
| 18 | -525 | 0.2 | air |  |
| 19 | 22.91 | 4.6 | 1.83633 | index 1.82814 at 0.6471 um, 1.84942 at 0.488 um |
| 20 | 61.411 | 3.34 | air |  |
| 21 | 719.556 | 5 | 1.85029 | index 1.83768 at 0.6471 um, 1.87133 at 0.488 um |
| 22 | 21.273 | 2.42 | air |  |
| 23 | 83.484 | 1 | 1.83685 | index 1.82965 at 0.6471 um, 1.84818 at 0.488 um |
| 24 | 21.776 | 6.49 | 1.56968 | index 1.56629 at 0.6471 um, 1.57482 at 0.488 um |
| 25 | -105.52 | 0.2 | air |  |
| 26 | infinity | 3 | gradient 1 |  |
| 27 | -34.055 | d27 | air |  |

Materials are the index at 0.5682 um, or a gradient glass of the table below. The indexes at the
other two wavelengths are in the remarks.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5682 | N00 | 1.508618 |
| 1 | 0.5682 | N01 | 6.387888E-03 |
| 1 | 0.5682 | N02 | 2.684886E-03 |
| 1 | 0.5682 | N03 | 2.8882E-05 |
| 1 | 0.5682 | N04 | -1.60811E-04 |
| 1 | 0.6471 | N00 | 1.505403 |
| 1 | 0.6471 | N01 | 6.359762E-03 |
| 1 | 0.6471 | N02 | 2.559614E-03 |
| 1 | 0.6471 | N03 | 3.7088E-05 |
| 1 | 0.6471 | N04 | -1.59504E-04 |
| 1 | 0.488 | N00 | 1.51389 |
| 1 | 0.488 | N01 | 6.612566E-03 |
| 1 | 0.488 | N02 | 2.746752E-03 |
| 1 | 0.488 | N03 | 3.9084E-05 |
| 1 | 0.488 | N04 | -1.67942E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | heading of the example |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | heading of the example |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | heading of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop moves on its own. The patent gives its two distances under the table; here it is surface
  13, so later surfaces have a number one higher than in the patent.
- The formula of the gradient is a drawing in the text. The coefficients are read as a series a0 +
  a1 x + a2 x² + a3 x³ + a4 x⁴. The text counts x from the flat front face of the last lens. Then
  the focal lengths would come out more than 10 % too long, the light would not come together, and
  the index would change by 0.10. With x counted from the vertex of the rear face, negative inside
  the glass, the focal lengths are right, the light comes together and the index changes by 0.031,
  as printed. So this is used, and the series is written out here from the front face.
- The table was read by an AI from the text of the patent and traced before it was taken.
