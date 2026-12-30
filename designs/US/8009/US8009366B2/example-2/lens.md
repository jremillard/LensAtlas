# Wide camera lens with two different curves up and sideways, 4 elements, 1.382 and 1.483 mm

- lens: US8009366B2/example-2
- source: US8009366B2
- example: Example 2, tables 4 and 5, in text.md
- type: fisheye lens
- elements: 4
- surfaces: sphere, even asphere, anamorphic asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.382, 1.483
- f_number: 2.73, 2.8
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
- Entrance pupil diameter 0.5296. This is in y. In x it is 0.5062.
- Fields, field angle in deg as (x, y): (0, 0), (30, 0), (50, 0), (70, 0), (80, 0), (0, 30), (0, 50).
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 17.576 | 0.800 | 1.77250 / 49.6 | element 1 |
| 2 | sphere | 4.666 | 3.698 | air |  |
| 3 | anamorphic asphere | y: -3.770, x: -3.446 | 0.800 | 1.53048 / 55.7 | element 2 |
| 4 | anamorphic asphere | y: 3.882, x: 3.579 | 1.553 | air |  |
| 5 | sphere | 5.382 | 2.105 | 1.77250 / 49.6 | element 3 |
| 6 | sphere | -4.824 | 1.556 | air |  |
| 7 | sphere | infinity | 0.982 | air | stop |
| 8 | even asphere | 19.588 | 1.449 | 1.53048 / 55.7 | element 4 |
| 9 | anamorphic asphere | y: -2.438, x: -2.291 | 1.000 | air |  |
| 10 | sphere | infinity | 0.800 | 1.54600 / 66.0 | filter |
| 11 | sphere | infinity | 0.300 | 1.51680 / 64.2 | cover glass |
| 12 | sphere | infinity | 0.920 | air | to the image |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -5.3288E-02 | 5.4145E-02 | -2.7728E-02 | 6.5536E-03 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 3.2569E-02 | -3.3842E-03 | 2.0294E-04 | -4.2223E-06 | 1.1748E-01 | 1.2347E-01 | 1.1022E-01 | 1.5047E-01 |
| 4 | 0 | 0 | 3.5689E-02 | 1.0104E-02 | -2.7728E-03 | 1.3645E-04 | 1.7562E-01 | -3.6903E-02 | -4.0283E-03 | -3.4404E-02 |
| 9 | 0 | 0 | -8.9790E-09 | -1.2849E-06 | 3.0508E-03 | -4.3159E-14 | 5.5471E+02 | 4.9267E+00 | 4.4586E-02 | 6.8160E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length | in x | 1.382 | mm | 0.005 | printed | Example 2 in text.md |
| fy | focal length | in y | 1.483 | mm | 0.005 | printed | Example 2 in text.md |

## Printed but not compared

- Curves and spot diagrams: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were tested with an independent ray tracer. The focal lengths come out as 1.382 in x
  and 1.483 in y. For a round stop the spots are 0.002 mm RMS on the axis, 0.004 at 30 deg, 0.004 at
  50 deg, 0.005 at 70 deg and 0.006 at 80 deg in x, and 0.007 at 30 deg, 0.005 at 50 deg and 0.015
  at 60 deg in y, each at its own best focus.
- The distance from the cover glass to the image is not printed. The 0.920 mm used here is the best
  focus on the axis.
- The patent prints an F-number for each direction, 2.73 in x and 2.8 in y. The spots are for a
  round stop that gives f/2.8.
