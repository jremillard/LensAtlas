# Projection television lens with field lens, 13.5 mm F/2.4, embodiment 3

- lens: US6577455B2/embodiment-3
- source: US6577455B2
- example: Preferred embodiment 3, Tables 3, 7 and 8, in text.md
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
| 1 | 70.21306 | 1.439945 | 1.728250/28.300 |  |
| 2 | 48.29054 | 8.367971 | air |  |
| 3 | 64.5281 | 1.200119 | 1.784720/25.700 |  |
| 4 | 45.21206 | 11.43699 | air |  |
| 5 | 89.31451 | 11.90622 | 1.761819/26.600 |  |
| 6 | -383.3717 | 2.78592 | air |  |
| 7 | 78.11034 | 6.481605 | 1.589130/61.200 |  |
| 8 | 24.75586 | 14.47902 | air |  |
| 9 | -83.51015 | 1.200062 | 1.518490/60.260 |  |
| 10 | 37.77846 | 18.8703 | air |  |
| 11 | 155.2491 | 12.39085 | 1.603110/60.690 |  |
| 12 | -38.50033 | 0.1999952 | air |  |
| 13 | -143.5822 | 1.199808 | 1.589130/61.270 |  |
| 14 | 32.72458 | 22.54605 | air |  |
| 15 | 53.15846 | 15.73388 | 1.755199/27.500 |  |
| 16 | -511.9763 | 5.819552 | air |  |
| 17 | -51.85663 | 23.99732 | 1.517420/52.150 |  |
| 18 | -48.7413 | 9.999685 | air |  |
| 19 | -64.26419 | 9.118378 | 1.755199/27.500 |  |
| 20 | 35.69465 | 5.492919 | 1.618000/63.400 |  |
| 21 | -59.58768 | 1.96161 | air |  |
| 22 | -314.3808 | 2 | 1.592700/35.450 |  |
| 23 | -994.1254 | 1.893011 | air |  |
| 24 | 52.42063 | 17.86148 | 1.666720/48.300 | stop, asphere |
| 25 | -119.3357 | 48 | air |  |
| 26 | 30 | 6 | 1.516800/64.200 | asphere |
| 27 | infinity | 1.1 | air |  |
| 28 | infinity | 2.74 | 1.471693/65.850 |  |
| 29 | infinity | 1.587231 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | -0.8425811 | -4.3091435E-07 | 2.064449E-10 | 7.3364344E-12 | -4.1993887E-14 |
| 26 | -1.077945 | -5.5224757E-06 | -4.186239E-08 | -6.3429754E-11 | 7.7374846E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.5 | mm | 0.054 | printed | Table 7 |
| magnification | magnification |  | -0.011494 |  | 0.0001 | printed | Table 7 |
| f_front | focal length without the field lens, surfaces 1 to 25 |  | 15.76 | mm | 0.06 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are for the green e line (546.1 nm); the indices of the table are those
  of the yellow d line.
- The table gives no distance behind the last surface; the last thickness is calculated.
- The object is the screen, 1118 mm away.
- The table was read by an AI from the text of the patent and traced before it was taken.
