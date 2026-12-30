# Wide camera lens with two different curves up and sideways, 4 elements, 1.360 and 1.402 mm

- lens: US8009366B2/example-3
- source: US8009366B2
- example: Example 3, tables 7 and 8, in text.md
- type: fisheye lens
- elements: 4
- surfaces: sphere, even asphere, anamorphic asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.360, 1.402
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
- Entrance pupil diameter 0.5007. This is in y. In x it is 0.4945.
- Fields, field angle in deg as (x, y): (0, 0), (30, 0), (50, 0), (70, 0), (80, 0), (0, 30), (0, 50).
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 35.019 | 0.800 | 1.77250 / 49.6 | element 1 |
| 2 | sphere | 4.628 | 3.410 | air |  |
| 3 | anamorphic asphere | y: -3.857, x: -3.867 | 0.800 | 1.53048 / 55.7 | element 2 |
| 4 | anamorphic asphere | y: 16.570, x: 12.014 | 1.567 | air |  |
| 5 | sphere | 7.412 | 1.820 | 1.84666 / 23.7 | element 3 |
| 6 | sphere | -7.023 | 1.627 | air |  |
| 7 | sphere | infinity | 0.707 | air | stop |
| 8 | even asphere | 19.585 | 1.586 | 1.53048 / 55.7 | element 4 |
| 9 | anamorphic asphere | y: -1.945, x: -1.913 | 1.000 | air |  |
| 10 | sphere | infinity | 0.800 | 1.54600 / 66.0 | filter |
| 11 | sphere | infinity | 0.300 | 1.51680 / 64.2 | cover glass |
| 12 | sphere | infinity | 0.940 | air | to the image |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -9.3867E-02 | 1.3502E-01 | -1.2144E-01 | 4.3171E-02 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 3.8757E-02 | -3.1585E-03 | 1.4996E-04 | -2.9934E-06 | 1.3668E-01 | 8.5729E-02 | 5.9388E-02 | 1.3199E-01 |
| 4 | 0 | 0 | 3.5418E-02 | 8.2886E-03 | -1.9399E-03 | 9.0172E-05 | 1.5703E-01 | 1.3221E-01 | 9.7593E-02 | 1.2046E-02 |
| 9 | 0 | 0 | -1.3499E-08 | 1.2350E-06 | 3.2886E-03 | -9.6787E-09 | 3.0818E+02 | 1.1274E+01 | 4.5406E-02 | 7.6804E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length | in x | 1.360 | mm | 0.005 | printed | Example 3 in text.md |
| fy | focal length | in y | 1.402 | mm | 0.005 | printed | Example 3 in text.md |

## Printed but not compared

- Curves and spot diagrams: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were tested with an independent ray tracer. The focal lengths come out as 1.36 in x
  and 1.402 in y. For a round stop the spots are 0.002 mm RMS on the axis, 0.006 at 30 deg in x,
  0.009 at 30 deg, 0.004 at 50 deg and 0.018 at 60 deg in y, and 0.007 at 50 deg in x with 40 deg in
  y, each at its own best focus.
- The distance from the cover glass to the image is not printed. The 0.940 mm used here is the best
  focus on the axis.
- The patent prints an F-number for each direction, 2.75 in x and 2.8 in y. The spots are for a
  round stop that gives f/2.8.
- The radius of surface 8 is printed as -19.585. With it the focal lengths are 1.532 and 1.580. With
  19.585 the printed 1.360 and 1.402 follow in both directions, the image falls as close to the
  cover glass as in examples 1 and 2, and the lens is sharp. The other two examples have a positive
  radius there too.
- The patent prints the focal length in x as "1,360".
