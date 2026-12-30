# Wide-angle zoom lens with a gradient along the axis, 28 to 48 mm, example 2

- lens: US4730906A/example-2
- source: US4730906A
- example: Example 2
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
| 1 | 28.8 | 2.25 | 38.3 | 18.2 | 11.15 | 37.4551 |
| 2 | 35 | 2.55 | 32.3 | 13.22 | 4.72 | 42.2104 |
| 3 | 48 | 2.9 | 24.3 | 2.28 | 1.31 | 52.1734 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.465 | 3.06 | 1.51718 | index 1.51414 at 0.6471 um, 1.52177 at 0.488 um |
| 2 | -919.11 | 0.2 | air |  |
| 3 | 98.688 | 1.2 | 1.83633 | index 1.82814 at 0.6471 um, 1.84942 at 0.488 um |
| 4 | 25.119 | 3.93 | air |  |
| 5 | 43.799 | 1.5 | 1.73088 | index 1.72170 at 0.6471 um, 1.74598 at 0.488 um |
| 6 | 30.483 | 5.09 | air |  |
| 7 | 1081.085 | 2.18 | 1.74351 | index 1.73396 at 0.6471 um, 1.75925 at 0.488 um |
| 8 | -230.069 | 1.98 | air |  |
| 9 | -82.02 | 1.2 | 1.62149 | index 1.61764 at 0.6471 um, 1.62740 at 0.488 um |
| 10 | 80.646 | 0.2 | air |  |
| 11 | 42.367 | 4.28 | 1.80843 | index 1.79712 at 0.6471 um, 1.82717 at 0.488 um |
| 12 | 927.908 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -368.365 | 3.74 | 1.78775 | index 1.78120 at 0.6471 um, 1.79807 at 0.488 um |
| 15 | -33.324 | 1.15 | 1.85029 | index 1.83768 at 0.6471 um, 1.87133 at 0.488 um |
| 16 | -67.654 | 0.2 | air |  |
| 17 | 93.816 | 2.5 | 1.80580 | index 1.79941 at 0.6471 um, 1.81578 at 0.488 um |
| 18 | -1903.529 | 0.2 | air |  |
| 19 | 23.039 | 5.24 | 1.83633 | index 1.82814 at 0.6471 um, 1.84942 at 0.488 um |
| 20 | 55.039 | 2.99 | air |  |
| 21 | 319.618 | 5 | 1.85029 | index 1.83768 at 0.6471 um, 1.87133 at 0.488 um |
| 22 | 20.934 | 3.05 | air |  |
| 23 | 76.266 | 1 | 1.83685 | index 1.82965 at 0.6471 um, 1.84818 at 0.488 um |
| 24 | 21.619 | 6.04 | 1.56968 | index 1.56629 at 0.6471 um, 1.57482 at 0.488 um |
| 25 | -111.609 | 0.2 | air |  |
| 26 | infinity | 3 | gradient 1 |  |
| 27 | -35.265 | d27 | air |  |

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
