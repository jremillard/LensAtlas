# Car camera lens that is wider sideways than up and down, 10 elements, 0.84 and 1.67 mm

- lens: US7457044B2/example-1
- source: US7457044B2
- example: example 1
- type: fisheye lens
- elements: 11
- surfaces: even asphere, anamorphic asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.84, 1.67
- f_number: 2.5, 2.3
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

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter 0.336.
- The number above is for y. In x it is 0.726.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, 40), (0, 60), (0, 86), (20, 0), (40,
  0), (50, 0).
- Wavelengths: 0.58756, 0.65628, 0.43584 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 19.400 | 1.300 | 1.785900 / 43.9296 |  |
| 2 | sphere | 10.002 | 2.789 | air |  |
| 3 | sphere | 16.294 | 1.300 | 1.785900 / 43.9296 |  |
| 4 | sphere | 5.887 | 2.766 | air |  |
| 5 | anamorphic asphere | y: -35.740, x: 6.623 | 1.300 | 1.525110 / 56.2216 |  |
| 6 | even asphere | 1.845 | 3.800 | air |  |
| 7 | anamorphic asphere | y: -2.908, x: -214.2 | 2.000 | 1.525110 / 56.2216 |  |
| 8 | anamorphic asphere | y: 11.517, x: 5.005 | 2.000 | air |  |
| 9 | sphere | 142.400 | 2.000 | 1.785900 / 43.9296 |  |
| 10 | sphere | -5.000 | -0.242 | air |  |
| 11 | sphere | infinity | 4.697 | air | stop |
| 12 | anamorphic asphere | y: -8.230, x: -49.63 | 2.000 | 1.525110 / 56.2216 |  |
| 13 | anamorphic asphere | y: -6.285, x: -46.03 | 0.200 | air |  |
| 14 | sphere | 14.725 | 3.300 | 1.589130 / 61.2401 |  |
| 15 | sphere | -4.000 | 1.000 | 1.846660 / 23.7826 |  |
| 16 | sphere | -7.197 | 0.200 | air |  |
| 17 | sphere | 14.506 | 1.000 | 1.846660 / 23.7826 |  |
| 18 | sphere | 3.950 | 3.500 | 1.516800 / 64.1988 |  |
| 19 | sphere | -19.648 | 2.000 | air |  |
| 20 | sphere | infinity | 3.000 | 1.516800 / 64.2000 |  |
| 21 | sphere | infinity | 0.000 | air |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.9400 | 5.746E-03 | -5.303E-04 | 8.060E-06 | -1.149E-05 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.1500 | -0.1500 | 1.892E-03 | -2.325E-04 | 9.894E-06 | -1.479E-07 | 0.3967 | -3.460E-04 | 2.603E-03 | 5.176E-02 |
| 7 | -0.1200 | -0.1200 | -3.047E-03 | 6.718E-04 | -8.296E-04 | 1.842E-04 | 0.3802 | 0.1939 | 0.1173 | 0.1933 |
| 8 | 0 | 0 | 3.690E-03 | 1.1144E-04 | -3.047E-04 | 1.094E-04 | 0.2509 | -0.4320 | -6.020E-02 | 0.1333 |
| 12 | 0 | 0 | -2.441E-04 | 6.638E-05 | -9.665E-06 | 0 | 0.8034 | -0.4876 | -0.2005 | 0 |
| 13 | 0 | 0 | 4.970E-04 | -1.292E-09 | 2.220E-06 | 7.294E-07 | -0.2740 | 8.881 | -0.5817 | -0.1917 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length | in y | 0.84 | mm | 0.005 | printed | table 13 |
| fx | focal length | in x | 1.67 | mm | 0.0067 | printed | table 13 |
| bfy | paraxial focus from surface 21 | in y | 0.000 | mm | 0.04 | printed | last distance of the table |
| bfx | paraxial focus from surface 21 | in x | 0.000 | mm | 0.04 | printed | last distance of the table |

## Printed but not compared

- Spot diagrams: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The focal lengths come out as 0.836 in y and 1.672 in x. The spots are 0.005 mm RMS on the
  axis, 0.004 at 20 deg, 0.005 at 40 deg, 0.010 at 60 deg, 0.032 at 86 deg in y, and 0.007 at 20
  deg, 0.029 at 40 deg, 0.064 at 50 deg in x.
- The patent prints an F-number for each direction, 2.5 in y and 2.3 in x. On the stop that gives
  3.44 mm in y and 4.47 mm in x. A round stop can not give both. The spots above are for a round
  stop of 3.44 mm.
- The radii are printed twice, in y with one more digit in the first table. That one is used.
- Rays up to 86 deg were tested. The patent goes to 100.2 deg in y.
- The plots of the patent (FIG. 11 to 16) are for 33.73, 63.53, 86.84 and 100.2 deg in y and 13.61,
  26.67, 38.81 and 43.38 deg in x. The fields above are round numbers chosen for the test.
