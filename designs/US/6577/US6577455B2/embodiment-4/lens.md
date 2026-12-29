# Projection television lens with field lens, 13.5 mm F/2.4, embodiment 4

- lens: US6577455B2/embodiment-4
- source: US6577455B2
- example: Preferred embodiment 4, Tables 4, 7 and 8, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.5
- f_number: 2.4
- half_field_deg: 40.7
- magnification: -0.011494
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens for a rear projection television with one small mirror chip, by Mitsubishi
Electric. The picture must be sharp and undistorted with only a few aspheric surfaces. A field lens
close to the chip lets the lamp light in and the picture light out.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1118 from surface 1.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.45096 | 1.452936 | 1.688930/31.180 |  |
| 2 | 51.99102 | 6.831234 | air |  |
| 3 | 65.36782 | 1.199972 | 1.805181/25.400 |  |
| 4 | 44.71786 | 12.32042 | air |  |
| 5 | 84.18424 | 13.84496 | 1.761821/26.500 |  |
| 6 | -373.1729 | 2.701687 | air |  |
| 7 | 80.06479 | 6.454946 | 1.622990/58.120 |  |
| 8 | 25.66796 | 14.62028 | air |  |
| 9 | -75.34499 | 1.200021 | 1.572501/57.800 |  |
| 10 | 41.93828 | 16.97976 | air |  |
| 11 | 147.5585 | 13.7981 | 1.603112/60.700 |  |
| 12 | -39.24367 | 0.1999986 | air |  |
| 13 | -374.3637 | 1.199953 | 1.617001/62.800 |  |
| 14 | 30.37915 | 21.39874 | air |  |
| 15 | 54.40781 | 13.30879 | 1.740769/27.800 |  |
| 16 | -376.7471 | 5.832303 | air |  |
| 17 | -50.95331 | 24.62839 | 1.570989/50.800 |  |
| 18 | -48.76819 | 14.2996 | air |  |
| 19 | -68.19446 | 8.924616 | 1.761800/26.950 |  |
| 20 | 36.91444 | 5.577453 | 1.617001/62.800 |  |
| 21 | -61.6499 | 3.667839 | air |  |
| 22 | -311.9814 | 2 | 1.595510/39.220 |  |
| 23 | -260.7429 | 4.706244 | air |  |
| 24 | 57.23223 | 16.73519 | 1.664220/49.200 | stop, asphere |
| 25 | -126.2804 | 48.14733 | air |  |
| 26 | 30 | 6 | 1.516800/64.200 | asphere |
| 27 | infinity | 1.1 | air |  |
| 28 | infinity | 2.74 | 1.471693/65.850 |  |
| 29 | infinity | 1.55086 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | -0.8985639 | -4.8519915E-07 | 2.5753013E-09 | 1.6427386E-11 | -1.3797487E-13 |
| 26 | -0.8448385 | -5.2556389E-06 | -5.1385261E-08 | -2.8134131E-11 | 1.8741209E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.5 | mm | 0.054 | printed | Table 7 |
| magnification | magnification |  | -0.011494 |  | 0.0001 | printed | Table 7 |
| f_front | focal length without the field lens, surfaces 1 to 25 |  | 15.75 | mm | 0.06 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are for the green e line (546.1 nm); the indices of the table are those
  of the yellow d line.
- The table gives no distance behind the last surface; the last thickness is calculated.
- The object is the screen, 1118 mm away.
- The table was read by an AI from the text of the patent and traced before it was taken.
