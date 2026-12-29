# Projection television lens with field lens, 13.5 mm F/2.4, embodiment 2

- lens: US6577455B2/embodiment-2
- source: US6577455B2
- example: Preferred embodiment 2, Tables 2, 7 and 8, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.5
- f_number: 2.4
- half_field_deg: 40.6
- magnification: -0.011494
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens for a rear projection television with one small mirror chip, by Mitsubishi
Electric. The picture must be sharp and undistorted without a single aspheric surface. A field lens
close to the chip lets the lamp light in and the picture light out.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1118 from surface 1.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.07931 | 1.199998 | 1.722500/29.200 |  |
| 2 | 48.69936 | 9.652649 | air |  |
| 3 | 65.43887 | 1.199995 | 1.806450/24.400 |  |
| 4 | 46.01268 | 11.66961 | air |  |
| 5 | 88.95522 | 11.28888 | 1.784720/25.700 |  |
| 6 | -369.6945 | 2.252814 | air |  |
| 7 | 74.67734 | 6.358819 | 1.622800/56.900 |  |
| 8 | 25.00916 | 14.52073 | air |  |
| 9 | -72.6193 | 1.199957 | 1.518229/59.000 |  |
| 10 | 38.62474 | 18.87486 | air |  |
| 11 | 169.8991 | 10.34046 | 1.617650/55.100 |  |
| 12 | -38.64463 | 0.1999944 | air |  |
| 13 | 1655.198 | 1.199997 | 1.603112/60.700 |  |
| 14 | 25.3659 | 25.58402 | air |  |
| 15 | 52.17227 | 13.7382 | 1.755200/27.580 |  |
| 16 | -274.212 | 5.313874 | air |  |
| 17 | -50.31065 | 25.00001 | 1.568832/56.300 |  |
| 18 | -43.98929 | 5.715987 | air |  |
| 19 | -66.74684 | 7.933292 | 1.784720/25.700 |  |
| 20 | 36.74598 | 5.215749 | 1.516800/64.170 |  |
| 21 | -47.31552 | 2.028399 | air |  |
| 22 | -312.8571 | 2 | 1.625882/35.700 |  |
| 23 | -214.6567 | 0.199994 | air |  |
| 24 | 66.4212 | 18.109 | 1.720000/43.700 | stop |
| 25 | -128.1075 | 48.46352 | air |  |
| 26 | 30 | 6 | 1.516800/64.200 |  |
| 27 | infinity | 1.1 | air |  |
| 28 | infinity | 2.74 | 1.471693/65.850 |  |
| 29 | infinity | 1.629275 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.5 | mm | 0.054 | printed | Table 7 |
| magnification | magnification |  | -0.011494 |  | 0.0001 | printed | Table 7 |
| f_front | focal length without the field lens, surfaces 1 to 25 |  | 15.77 | mm | 0.06 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are for the green e line (546.1 nm); the indices of the table are those
  of the yellow d line.
- The table gives no distance behind the last surface; the last thickness is calculated.
- The object is the screen, 1118 mm away.
- The table was read by an AI from the text of the patent and traced before it was taken.
