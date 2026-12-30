# Viewfinder with real image

- lens: US6130714A/embodiment-1-finder
- source: US6130714A
- example: TABLES 1 and 2 in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 29.3
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kabushiki Kaisha from the patent "Branch image pickup and view system".
It has 10 elements and 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 29.3 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the pupil of the eye lies there.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22 | 2.2 | 1.78472 / 25.7 | element 1 |
| 2 | -167.733 | 0.1 | air |  |
| 3 | 15.328 | 1 | 1.7725 / 49.6 | element 2 |
| 4 | 5.731 | 3.89 | air |  |
| 5 | -6.787 | 1.5 | 1.6516 / 58.5 | element 3 |
| 6 | -56.816 | 11.55 | air |  |
| 7 | 11.004 | 1.3 | 1.755 / 52.3 | element 4 |
| 8 | -40.098 | 0.1 | air |  |
| 9 | 8.686 | 1.4 | 1.6968 / 55.5 | element 5 |
| 10 | -15.529 | 0.19 | air |  |
| 11 | -8.663 | 0.8 | 1.68893 / 31.1 | element 6 |
| 12 | 6.178 | 1.17 | air |  |
| 13 | 41.44 | 1.5 | 1.7725 / 49.6 | element 7 |
| 14 | -7.889 | 0.8 | air |  |
| 15 | infinity | 5.6 | 1.51633 / 64.1 | beam splitter |
| 16 | infinity | 0.8 | air |  |
| 17 | -8.154 | 1 | 1.83481 / 42.7 | element 8 |
| 18 | 10.212 | 3.19 | air |  |
| 19 | 47.85 | 4 | 1.84666 / 23.8 | element 9 |
| 20 | -10.239 | 1.03 | air | asphere |
| 21 | infinity | 1 | 1.51633 / 64.1 | glass of the field frame |
| 22 | infinity | 1.43 | air |  |
| 23 | infinity | 23 | 1.49176 / 57.4 | prism with three mirrors, drawn straight |
| 24 | infinity | 1.8 | air |  |
| 25 | 13.683 | 2.5 | 1.49176 / 57.4 | element 10, asphere |
| 26 | -34.096 | 1.8 | air |  |
| 27 | infinity | 1.5 | 1.49176 / 57.4 | cover glass |
| 28 | infinity | 12 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | -0.00084555 | 3.0826E-05 | -3.5788E-07 |
| 25 | 0 | -0.00010715 | -3.3418E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_40 | focal length of surfaces 17 to 18 |  | -5.3 | mm | 0.02 | printed | TABLE 2 in text.md |
| f_C | focal length of surfaces 19 to 20 |  | 10.29 | mm | 0.02 | printed | TABLE 2 in text.md |
| f_50 | focal length of surfaces 25 to 26 |  | 20.21 | mm | 0.02 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.420; the light reaches the eye with -1.00
  diopters. The picture is upside down in the calculation; the mirrors or prisms of the real finder
  turn it upright.
- This is the finder of a camera that uses the same front lens as the sensor (embodiment-1-camera).
  Surfaces 1 to 14 are that lens, from TABLE 1; the rest is TABLE 2.
- The patent prints a half field of 29.3 degrees in front and 12.8 degrees at the eye. Their
  tangents give 0.405, a little less than the calculated 0.420 on the axis, because the edge of the
  picture is drawn in by distortion.
- The eye is 12 mm behind the last surface (L_E), and the light bundle there is 4 mm wide (ER).
- The table was read by an AI from the text of the patent and traced before it was taken.
