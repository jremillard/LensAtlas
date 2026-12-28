# Car camera lens that is wider sideways than up and down, 10 elements, 0.85 and 1.67 mm

- lens: US7457044B2/example-3
- source: US7457044B2
- example: example 3
- type: fisheye lens
- elements: 11
- surfaces: even asphere, anamorphic asphere, toroid with asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.85, 1.67
- f_number: 2.8, 2.3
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
- Entrance pupil diameter 0.304.
- The number above is for y. In x it is 0.726.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, 40), (0, 60), (20, 0), (40, 0).
- Wavelengths: 0.58756, 0.65628, 0.43584 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 19.400 | 1.300 | 1.785900 / 43.9296 |  |
| 2 | sphere | 10.037 | 2.852 | air |  |
| 3 | sphere | 16.848 | 1.311 | 1.785900 / 43.9296 |  |
| 4 | sphere | 5.892 | 2.685 | air |  |
| 5 | anamorphic asphere | y: -26.515, x: 9.283 | 1.300 | 1.525110 / 56.2216 |  |
| 6 | even asphere | 1.911 | 3.800 | air |  |
| 7 | toroid with asphere | y: -1.557, x: infinity | 2.000 | 1.525110 / 56.2216 |  |
| 8 | anamorphic asphere | y: -10.954, x: 6.436 | 2.000 | air |  |
| 9 | sphere | 53.358 | 2.000 | 1.785900 / 43.9296 |  |
| 10 | sphere | -5.35 | -0.242 | air |  |
| 11 | sphere | infinity | 4.626 | air | stop |
| 12 | anamorphic asphere | y: -24.638, x: -10.47 | 2.000 | 1.525110 / 56.2216 |  |
| 13 | anamorphic asphere | y: -6.700, x: -6.216 | 0.200 | air |  |
| 14 | sphere | 28.089 | 3.300 | 1.589130 / 61.2401 |  |
| 15 | sphere | -4.000 | 1.000 | 1.846660 / 23.7826 |  |
| 16 | sphere | -7.011 | 0.200 | air |  |
| 17 | sphere | 309.659 | 1.000 | 1.846660 / 23.7826 |  |
| 18 | sphere | 3.950 | 3.500 | 1.516800 / 64.1988 |  |
| 19 | sphere | -7.278 | 2.000 | air |  |
| 20 | sphere | infinity | 3.000 | 1.516800 / 64.2000 |  |
| 21 | sphere | infinity | 0.000 | air |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.9400 | 4.665E-03 | -1.484E-03 | -4.897E-04 | -5.721E-05 |
| 7 | 0 | -4.302E-04 | -3.316E-03 | 2.148E-03 | -2.821E-05 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.1500 | -0.1500 | 1.399E-03 | -1.295E-04 | 5.604E-06 | -9.136E-08 | 0.6096 | 0.1043 | 7.954E-02 | 9.558E-02 |
| 8 | 0 | 0 | 6.266E-03 | 5.954E-04 | -2.740E-04 | 7.384E-05 | 0.3798 | -0.1153 | 3.420E-02 | 0.1150 |
| 12 | 0 | 0 | -6.779E-04 | 4.557E-05 | -1.205E-05 | 0 | 0.2577 | -0.8575 | -0.1728 | 0 |
| 13 | 0 | 0 | 9.047E-04 | -1.822E-05 | 2.435E-06 | -8.101E-07 | -0.2224 | 8.388E-02 | -0.7666 | -0.2180 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length | in y | 0.85 | mm | 0.005 | printed | table 13 |
| fx | focal length | in x | 1.67 | mm | 0.0067 | printed | table 13 |
| bfy | paraxial focus from surface 21 | in y | 0.000 | mm | 0.04 | printed | last distance of the table |
| bfx | paraxial focus from surface 21 | in x | 0.000 | mm | 0.04 | printed | last distance of the table |

## Printed but not compared

- Spot diagrams: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The focal lengths come out as 0.851 in y and 1.668 in x. The spots are 0.011 mm RMS on the
  axis, 0.015 at 20 deg, 0.025 at 40 deg, 0.030 at 60 deg in y, and 0.011 at 20 deg, 0.063 at 40 deg
  in x.
- The patent prints an F-number for each direction, 2.8 in y and 2.3 in x. On the stop that gives
  3.44 mm in y and 4.48 mm in x. A round stop can not give both. The spots above are for a round
  stop of 3.44 mm.
- The radii are printed twice, in y with one more digit in the first table. That one is used.
- AR of surface 5 is printed as 1.399E-02, in the text and on the page. It is taken as 1.399E-03
  here. The other two examples have 1.892E-03 and 1.192E-03 there, and with the printed number no
  light gets through beyond 32 deg in y. With the changed one the picture is sharp up to 60 deg.
  Beyond about 70 deg light is lost even so, so another number may be wrong. The sign of A8 of
  surface 6 (printed -4.897E-04) is the best candidate: with plus, all rays at 87.40 deg in y get
  through, and the spot at 43.42 deg in x falls from 0.076 to 0.013 mm. That is no proof, so it
  stays as printed.
- The plots of the patent (FIG. 11 to 16) are for 33.25, 63.40, 87.40 and 99.27 deg in y and 13.64,
  26.74, 38.88 and 43.42 deg in x. The fields above are round numbers chosen for the test.
