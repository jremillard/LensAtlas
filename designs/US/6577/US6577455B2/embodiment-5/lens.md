# Projection television lens with field lens, 13.5 mm F/2.4, embodiment 5

- lens: US6577455B2/embodiment-5
- source: US6577455B2
- example: Preferred embodiment 5, Tables 5, 7 and 8, in text.md
- type: projection lens
- elements: 15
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
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.19863 | 1.433856 | 1.647690/33.840 |  |
| 2 | 53.22559 | 6.324664 | air |  |
| 3 | 66.76286 | 1.19975 | 1.846660/23.780 |  |
| 4 | 44.45651 | 12.3501 | air |  |
| 5 | 85.71198 | 13.34482 | 1.784720/25.760 |  |
| 6 | -363.9079 | 2.644542 | air |  |
| 7 | 80.51025 | 6.448506 | 1.620410/60.120 |  |
| 8 | 25.18035 | 14.63462 | air |  |
| 9 | -78.02526 | 1.211743 | 1.583126/59.400 |  |
| 10 | 41.85947 | 16.74787 | air |  |
| 11 | 149.0492 | 13.83491 | 1.593800/61.400 |  |
| 12 | -38.3382 | 0.1999994 | air |  |
| 13 | -434.1413 | 1.2 | 1.603001/65.500 |  |
| 14 | 29.54462 | 20.97943 | air |  |
| 15 | 52.26723 | 13.60528 | 1.740770/27.600 |  |
| 16 | -478.2729 | 3.747369 | air |  |
| 17 | -50.55113 | 25 | 1.517420/52.150 |  |
| 18 | -47.19442 | 14.25737 | air |  |
| 19 | -66.49834 | 9.010666 | 1.755199/27.500 |  |
| 20 | 32.84297 | 5.629245 | 1.620000/62.190 |  |
| 21 | -60.52164 | 4.22716 | air |  |
| 22 | -678.0777 | 2 | 1.567322/42.817 |  |
| 23 | -1597.84 | 4.279728 | air |  |
| 24 | 54.44041 | 17.30742 | 1.670029/47.300 | stop, asphere |
| 25 | -125.039 | 48.33528 | air | asphere |
| 26 | 30 | 6 | 1.516800/64.200 | asphere |
| 27 | infinity | 1.1 | air |  |
| 28 | infinity | 2.74 | 1.471693/65.850 |  |
| 29 | infinity | 1.640302 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | -0.5549417 | 3.9028401E-07 | 1.3076755E-09 | 1.3015012E-12 | -6.1728323E-15 |
| 25 | -1.063093 | 1.123214E-07 | 1.6989857E-08 | -1.2407091E-10 | 3.4614369E-13 |
| 26 | -0.5344878 | -3.6269359E-06 | -5.1342527E-08 | -3.7697598E-11 | 3.3861608E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.5 | mm | 0.054 | printed | Table 7 |
| magnification | magnification |  | -0.011507 |  | 0.0001 | printed | Table 7 |
| f_front | focal length without the field lens, surfaces 1 to 25 |  | 15.78 | mm | 0.06 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints 1.99975 for the thickness of the second lens (surface 3). In the other
  five embodiments it is 1.2, and with 1.19975 all printed focal lengths and the magnification
  follow from the table; with 1.99975 they are 0.6 % off.
- The printed focal lengths are for the green e line (546.1 nm); the indices of the table are those
  of the yellow d line.
- The table gives no distance behind the last surface; the last thickness is calculated.
- The object is the screen, 1118 mm away.
- The table was read by an AI from the text of the patent and traced before it was taken.
