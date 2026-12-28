# Car camera lens that is wider sideways than up and down, 10 elements, 0.81 and 1.65 mm

- lens: US7457044B2/example-2
- source: US7457044B2
- example: example 2
- type: fisheye lens
- elements: 11
- surfaces: even asphere, anamorphic asphere, toroid with asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.81, 1.65
- f_number: 2.8, 2.8
- wavelength_um: 0.58756
- reading: AI

## Description

A lens for the camera at the back of a car. It sees more than 180 degrees sideways, but less up and
down, because the plastic lenses have another curve in each direction. By Konica Minolta, from the
patent "Ultra wide angle imaging optical system, ultra wide angle imaging lens device, and image
sensing apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right. Where a surface
  has two radii, y: is the one in the y-z plane and x: the one in the x-z plane. y is sideways, x is
  up and down.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR ((1-DP)
  x² + (1+DP) y²)⁵, with cx and cy one over the radii. This is formula (5) of the patent.
- Toroid with asphere: a curve z(y) = c y² / (1 + sqrt(1 - (1+K) c² y²)) + A4 y⁴ + A6 y⁶ + A8 y⁸ +
  A10 y¹⁰, with c from the radius in y, is turned around an axis parallel to y. The radius in x is
  infinite here, so the curve is only moved along x, and the surface is a cylinder.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter 0.289.
- The number above is for y. In x it is 0.589.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, 40), (0, 60), (0, 86), (20, 0), (40,
  0).
- Wavelengths: 0.58756, 0.65628, 0.43584 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 19.279 | 1.319 | 1.785900 / 43.9296 |  |
| 2 | sphere | 10.032 | 2.919 | air |  |
| 3 | sphere | 17.489 | 1.300 | 1.785900 / 43.9296 |  |
| 4 | sphere | 5.942 | 2.478 | air |  |
| 5 | anamorphic asphere | y: -52.962, x: 7.909 | 1.300 | 1.525110 / 56.2216 |  |
| 6 | even asphere | 1.658 | 3.800 | air |  |
| 7 | toroid with asphere | y: -1.223, x: infinity | 2.000 | 1.525110 / 56.2216 |  |
| 8 | anamorphic asphere | y: -5.251, x: 6.422 | 2.000 | air |  |
| 9 | sphere | 14.651 | 2.000 | 1.785900 / 43.9296 |  |
| 10 | sphere | -7.001 | -0.142 | air |  |
| 11 | sphere | infinity | 4.736 | air | stop |
| 12 | anamorphic asphere | y: -6.372, x: -9.043 | 2.000 | 1.525110 / 56.2216 |  |
| 13 | anamorphic asphere | y: -4.226, x: -5.784 | 0.200 | air |  |
| 14 | sphere | 11.498 | 3.300 | 1.589130 / 61.2401 |  |
| 15 | sphere | -4.029 | 1.000 | 1.846660 / 23.7826 |  |
| 16 | sphere | -11.847 | 0.200 | air |  |
| 17 | sphere | infinity | 1.000 | 1.846660 / 23.7826 |  |
| 18 | sphere | 4.029 | 3.500 | 1.589130 / 61.2401 |  |
| 19 | sphere | -8.330 | 2.000 | air |  |
| 20 | sphere | infinity | 3.000 | 1.516800 / 64.2000 |  |
| 21 | sphere | infinity | 0.000 | air |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.9400 | 1.251E-03 | 2.065E-03 | -6.694E-04 | 3.511E-05 |
| 7 | 0 | 3.085E-03 | 2.532E-03 | 2.960E-04 | 1.860E-04 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.4500 | -0.4500 | 1.192E-03 | -1.965E-04 | 6.231E-06 | -5.066E-08 | 0.5228 | 7.922E-02 | 6.992E-02 | 0.1415 |
| 8 | 0 | 0 | 6.873E-03 | -5.562E-05 | 6.173E-05 | 6.400E-06 | 0.4938 | -0.8732 | 0.6233 | -0.2870 |
| 12 | 0 | 0 | -1.597E-03 | 3.3363E-05 | -4.160E-05 | 1.5033E-06 | 5.363E-02 | -0.9054 | -4.095E-02 | 0.1200 |
| 13 | 0 | 0 | 2.220E-04 | -5.449E-05 | 9.797E-07 | -1.554E-06 | 0.5738 | 0.1296 | -0.9281 | -5.949E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length | in y | 0.81 | mm | 0.005 | printed | table 13 |
| fx | focal length | in x | 1.65 | mm | 0.0066 | printed | table 13 |
| bfy | paraxial focus from surface 21 | in y | 0.000 | mm | 0.04 | printed | last distance of the table |
| bfx | paraxial focus from surface 21 | in x | 0.000 | mm | 0.04 | printed | last distance of the table |

## Printed but not compared

- Spot diagrams: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The focal lengths come out as 0.810 in y and 1.653 in x. The spots are 0.015 mm RMS on the
  axis, 0.026 at 20 deg, 0.050 at 40 deg, 0.085 at 60 deg, 0.144 at 86 deg in y, and 0.016 at 20
  deg, 0.020 at 40 deg in x.
- The patent prints an F-number for each direction, 2.8 in y and 2.8 in x. On the stop that gives
  3.54 mm in y and 3.66 mm in x. A round stop can not give both. The spots above are for a round
  stop of 3.54 mm.
- The radii are printed twice, in y with one more digit in the first table. That one is used.
- The plots of the patent (FIG. 11 to 16) are for 34.41, 63.93, 86.84 and 99.02 deg in y and 13.70,
  26.72, 38.74 and 43.24 deg in x. The fields above are round numbers chosen for the test.
