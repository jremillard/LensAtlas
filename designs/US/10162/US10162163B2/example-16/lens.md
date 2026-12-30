# Imaging lens for near objects, 13 elements, 11.7 mm

- lens: US10162163B2/example-16
- source: US10162163B2
- example: Example 16, in text.md
- type: macro lens
- elements: 13
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.7
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 13 elements with 15 aspheric surfaces. The focal length is 11.7 mm. It images an
object 18.1 mm in front of it with a magnification of -0.85. The numerical aperture on the side of
the object is 0.21.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 18.1 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.21.
- Field: image heights up to 4.92.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 4.44 | 1.78069 / 28.19 |  |
| 2 | -16.891 | 2.71 | air | asphere |
| 3 | -16.322 | 3.3 | 1.64216 / 38.89 | asphere |
| 4 | 22.199 | 2.69 | air | asphere |
| 5 | 24.152 | 4.5 | 1.497 / 81.61 | asphere |
| 6 | -21.05 | 0.1 | air |  |
| 7 | 19.474 | 4.83 | 1.497 / 81.61 |  |
| 8 | -21.043 | 0.1 | air | asphere |
| 9 | 8.264 | 3.16 | 1.6177 / 60.46 |  |
| 10 | 31.355 | 0.7 | 1.72047 / 34.71 |  |
| 11 | 5.948 | 1.85 | air |  |
| 12 | infinity | 0.7 | air | stop |
| 13 | -18.538 | 0.7 | 1.72047 / 34.71 |  |
| 14 | 8.011 | 1.71 | 1.618 / 63.33 |  |
| 15 | 19.989 | 0.79 | air |  |
| 16 | 14.32 | 3.99 | 1.497 / 81.61 | asphere |
| 17 | -16.644 | 0.1 | air | asphere |
| 18 | 15 | 2.47 | 1.497 / 81.61 | asphere |
| 19 | 19.201 | 3.2 | air | asphere |
| 20 | 12.099 | 3.93 | 1.6349 / 23.88 | asphere |
| 21 | -38.092 | 1.78 | air | asphere |
| 22 | -19.577 | 0.7 | 1.53368 / 55.90 | asphere |
| 23 | 105.748 | 1.78 | air | asphere |
| 24 | -11.682 | 1 | 1.53368 / 55.90 | asphere |
| 25 | 32.477 | 1.04 | air | asphere |
| 26 | infinity | 0.38 | 1.5164 / 65.06 | plane plate |
| 27 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -1.232 | 0 |
| 3 | 0 | 3.85355E-06 |
| 4 | 0 | -5.02295E-06 |
| 5 | -3.224 | -2.82481E-05 |
| 8 | -1.801 | 7.66872E-07 |
| 16 | -0.579 | 1.13991E-06 |
| 17 | 0 | 2.37246E-06 |
| 18 | 0 | 1.24827E-05 |
| 19 | 0 | -8.252E-06 |
| 20 | -2.866 | 1.79188E-04 |
| 21 | 0 | 5.51534E-06 |
| 22 | 0 | 3.73931E-06 |
| 23 | 0 | -1.36482E-06 |
| 24 | 0 | 5.28357E-06 |
| 25 | 0 | -3.99482E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.7 | mm | 0.0468 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.85 |  | 0.017 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
