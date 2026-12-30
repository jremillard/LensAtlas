# Wide camera lens with two different curves up and sideways, 4 elements, 1.374 and 1.475 mm

- lens: US8009366B2/example-1
- source: US8009366B2
- example: Example 1, tables 1 and 2, in text.md
- type: fisheye lens
- elements: 4
- surfaces: sphere, even asphere, anamorphic asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.374, 1.475
- f_number: 2.75, 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for cameras in cars and for monitoring by Konica Minolta from the patent "Super wide-angle
lens". It sees 160 degrees sideways and less up and down, because three plastic faces have another
curve in each direction.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right. Where a surface
  has two radii, y: is the one in the y-z plane and x: the one in the x-z plane. x is sideways, y is
  up and down.
- Thickness is the distance to the next surface along z.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR ((1-DP)
  x² + (1+DP) y²)⁵, with cx and cy one over the radii.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter 0.5268. This is in y. In x it is 0.4996.
- Fields, field angle in deg as (x, y): (0, 0), (30, 0), (50, 0), (70, 0), (80, 0), (0, 30), (0, 50).
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 20.243 | 0.800 | 1.77250 / 49.6 | element 1 |
| 2 | sphere | 4.652 | 3.682 | air |  |
| 3 | anamorphic asphere | y: -3.570, x: -3.508 | 0.800 | 1.53048 / 55.7 | element 2 |
| 4 | anamorphic asphere | y: 4.458, x: 3.799 | 1.553 | air |  |
| 5 | sphere | 5.547 | 2.090 | 1.83400 / 37.3 | element 3 |
| 6 | sphere | -5.703 | 1.667 | air |  |
| 7 | sphere | infinity | 0.935 | air | stop |
| 8 | even asphere | 16.410 | 1.473 | 1.53048 / 55.7 | element 4 |
| 9 | anamorphic asphere | y: -2.421, x: -2.263 | 1.000 | air |  |
| 10 | sphere | infinity | 0.800 | 1.54600 / 66.0 | filter |
| 11 | sphere | infinity | 0.300 | 1.51680 / 64.2 | cover glass |
| 12 | sphere | infinity | 0.940 | air | to the image |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -5.3297E-02 | 5.2083E-02 | -2.6928E-02 | 5.9708E-03 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 3.2854E-02 | -3.3358E-03 | 2.0606E-04 | -4.5073E-06 | 1.2341E-01 | 1.2140E-01 | 1.2186E-01 | 1.8398E-01 |
| 4 | 0 | 0 | 3.1317E-02 | 9.6216E-03 | -2.7753E-03 | 1.6634E-04 | 1.8262E-01 | -4.2823E-02 | -2.2960E-02 | -5.5396E-02 |
| 9 | 0 | 0 | -7.4771E-09 | -8.4325E-04 | 3.1644E-03 | -5.9492E-14 | 5.5140E+02 | 3.1465E-01 | 7.9163E-02 | 6.3035E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length | in x | 1.374 | mm | 0.005 | printed | Example 1 in text.md |
| fy | focal length | in y | 1.475 | mm | 0.005 | printed | Example 1 in text.md |

## Printed but not compared

- Curves and spot diagrams: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were tested with an independent ray tracer. The focal lengths come out as 1.374 in x
  and 1.474 in y. For a round stop the spots are 0.002 mm RMS on the axis, 0.004 at 30 deg, 0.005 at
  50 deg, 0.004 at 70 deg and 0.005 at 80 deg in x, and 0.006 at 30 deg, 0.005 at 50 deg and 0.016
  at 60 deg in y, each at its own best focus.
- The distance from the cover glass to the image is not printed. The 0.940 mm used here is the best
  focus on the axis.
- The patent prints an F-number for each direction, 2.75 in x and 2.8 in y. The spots are for a
  round stop that gives f/2.8.
