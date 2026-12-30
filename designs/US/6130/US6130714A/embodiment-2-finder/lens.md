# Viewfinder with real image

- lens: US6130714A/embodiment-2-finder
- source: US6130714A
- example: TABLES 3 and 4 in text.md
- type: viewfinder
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kabushiki Kaisha from the patent "Branch image pickup and view system".
It has 12 elements and 2 aspheric surfaces.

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
- Half field: 30.1 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the pupil of the eye lies there.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.335 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | 9.757 | 0.44 | air |  |
| 3 | 11.554 | 3.1 | 1.60311 / 60.7 | element 2 |
| 4 | -66.121 | 0.7 | air |  |
| 5 | infinity | 0.8 | 1.83481 / 42.7 | element 3 |
| 6 | 4.806 | 1.69 | air |  |
| 7 | -25.898 | 0.8 | 1.6968 / 55.5 | element 4 |
| 8 | 7.983 | 0.1 | air |  |
| 9 | 7.247 | 1.7 | 1.84666 / 23.9 | element 5 |
| 10 | infinity | 10.03 | air |  |
| 11 | 5.953 | 1.3 | 1.7725 / 49.6 | element 6 |
| 12 | infinity | 1.23 | air |  |
| 13 | -7.328 | 0.8 | 1.78472 / 25.7 | element 7 |
| 14 | 7.328 | 0.31 | air |  |
| 15 | -170 | 1.3 | 1.72916 / 54.7 | element 8 |
| 16 | -7.672 | 0.1 | air |  |
| 17 | 13.219 | 1.5 | 1.72916 / 54.7 | element 9 |
| 18 | -10.101 | 1 | air |  |
| 19 | infinity | 5 | 1.51633 / 64.1 | beam splitter |
| 20 | infinity | 0.8 | air |  |
| 21 | -8.154 | 1 | 1.83481 / 42.7 | element 10 |
| 22 | 10.212 | 3.19 | air |  |
| 23 | 47.85 | 4 | 1.84666 / 23.8 | element 11 |
| 24 | -10.239 | 1.04 | air | asphere |
| 25 | infinity | 1 | 1.51633 / 64.1 | glass of the field frame |
| 26 | infinity | 1.43 | air |  |
| 27 | infinity | 23 | 1.49176 / 57.4 | prism with three mirrors, drawn straight |
| 28 | infinity | 1.8 | air |  |
| 29 | 13.683 | 2.5 | 1.49176 / 57.4 | element 12, asphere |
| 30 | -34.096 | 1.8 | air |  |
| 31 | infinity | 1.5 | 1.49176 / 57.4 | cover glass |
| 32 | infinity | 12 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 24 | 0 | -0.00084555 | 3.0826E-05 | -3.5788E-07 |
| 29 | 0 | -0.00010715 | -3.3418E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_40 | focal length of surfaces 21 to 22 |  | -5.3 | mm | 0.02 | printed | TABLE 4 in text.md |
| f_C | focal length of surfaces 23 to 24 |  | 10.29 | mm | 0.02 | printed | TABLE 4 in text.md |
| f_50 | focal length of surfaces 29 to 30 |  | 20.21 | mm | 0.02 | printed | TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.407; the light reaches the eye with -1.01
  diopters. The picture is upside down in the calculation; the mirrors or prisms of the real finder
  turn it upright.
- This is the finder of a camera that uses the same front lens as the sensor (embodiment-2-camera).
  Surfaces 1 to 18 are that lens, from TABLE 3; the rest is TABLE 4.
- The patent prints a half field of 30.1 degrees in front and 12.5 degrees at the eye. Their
  tangents give 0.382, a little less than the calculated 0.407 on the axis, because the edge of the
  picture is drawn in by distortion.
- The eye is 12 mm behind the last surface (L_E), and the light bundle there is 4 mm wide (ER).
- The table was read by an AI from the text of the patent and traced before it was taken.
