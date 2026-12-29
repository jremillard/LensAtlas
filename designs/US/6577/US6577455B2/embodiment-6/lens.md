# Projection television lens with field lens, 13.5 mm F/2.4, embodiment 6

- lens: US6577455B2/embodiment-6
- source: US6577455B2
- example: Preferred embodiment 6, Tables 6, 7 and 8, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.5
- f_number: 2.4
- half_field_deg: 40.7
- magnification: -0.011507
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
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.43409 | 1.34933 | 1.636360/35.340 |  |
| 2 | 52.3854 | 5.879421 | air |  |
| 3 | 64.9835 | 1.209907 | 1.805181/25.400 |  |
| 4 | 43.11348 | 13.17439 | air |  |
| 5 | 93.36637 | 13.91581 | 1.761819/26.600 |  |
| 6 | -317.3023 | 3.345759 | air |  |
| 7 | 90.22381 | 6.698748 | 1.638540/55.500 |  |
| 8 | 25.39155 | 15.31231 | air |  |
| 9 | -65.78767 | 1.199981 | 1.559819/56.014 |  |
| 10 | 43.01645 | 14.0852 | air |  |
| 11 | 140.4263 | 15.31696 | 1.603110/60.690 |  |
| 12 | -37.52746 | 0.1999987 | air |  |
| 13 | 1796.544 | 1.200002 | 1.651597/58.500 |  |
| 14 | 29.90319 | 23.2087 | air |  |
| 15 | 52.57905 | 13.6898 | 1.755200/27.530 |  |
| 16 | -473.4674 | 4.790808 | air |  |
| 17 | -54.29796 | 24.62168 | 1.531717/48.841 |  |
| 18 | -48.65431 | 12.36468 | air |  |
| 19 | -59.41306 | 6.270782 | 1.761798/27.100 |  |
| 20 | 37.80685 | 5.012923 | 1.592400/68.300 |  |
| 21 | -78.71179 | 3.144209 | air |  |
| 22 | 44.76271 | 16.53947 | 1.658440/50.880 | stop, asphere |
| 23 | -108.3318 | 49.25056 | air | asphere |
| 24 | 30 | 6 | 1.516800/64.200 | asphere |
| 25 | infinity | 1.1 | air |  |
| 26 | infinity | 2.74 | 1.471693/65.850 |  |
| 27 | infinity | 1.589223 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 22 | 0.4309292 | 9.8301052E-07 | 4.6928997E-09 |
| 23 | -10.32267 | 3.6551641E-06 | 7.8845528E-09 |
| 24 | -0.6293088 | -3.6114262E-06 | -4.5696289E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.5 | mm | 0.054 | printed | Table 7 |
| magnification | magnification |  | -0.011507 |  | 0.0001 | printed | Table 7 |
| f_front | focal length without the field lens, surfaces 1 to 23 |  | 15.77 | mm | 0.06 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the coefficient A6 (E) of surface 23 is printed 7.8845528e-8. With e-9 all rays come
  together within 0.05 mm; as printed they spread over 10 mm.
- The printed focal lengths are for the green e line (546.1 nm); the indices of the table are those
  of the yellow d line.
- The table gives no distance behind the last surface; the last thickness is calculated.
- The object is the screen, 1118 mm away.
- The table was read by an AI from the text of the patent and traced before it was taken.
