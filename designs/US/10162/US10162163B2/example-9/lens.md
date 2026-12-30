# Imaging lens for near objects, 14 elements, 29.3 mm

- lens: US10162163B2/example-9
- source: US10162163B2
- example: Example 9, in text.md
- type: macro lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 29.3
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 14 elements with 10 aspheric surfaces. The focal length is 29.3 mm. It images an
object 22.0 mm in front of it with a magnification of -0.4. The numerical aperture on the side of
the object is 0.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 22 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.08.
- Field: image heights up to 9.99.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.667 | 12.54 | 1.744 / 44.78 |  |
| 2 | 110.182 | 0.7 | air |  |
| 3 | 56.524 | 7.98 | 1.854 / 40.39 |  |
| 4 | 340.596 | 19.31 | air |  |
| 5 | -15.539 | 1.5 | 1.5836 / 30.33 | asphere |
| 6 | 15.144 | 5.22 | air | asphere |
| 7 | 20.286 | 4.7 | 1.497 / 81.61 |  |
| 8 | -15.19 | 1.55 | air |  |
| 9 | -43.387 | 2.25 | 1.84666 / 23.78 |  |
| 10 | -15.214 | 0.7 | 1.72047 / 34.71 |  |
| 11 | 103.583 | 0.65 | air |  |
| 12 | infinity | -0.35 | air | stop |
| 13 | 18.24 | 3.36 | 1.53366 / 55.96 | asphere |
| 14 | -15.418 | 0.3 | air | asphere |
| 15 | -16.568 | 0.7 | 1.72047 / 34.71 |  |
| 16 | 47.648 | 2.98 | 1.618 / 63.33 |  |
| 17 | -21.174 | 0.1 | air |  |
| 18 | 25.501 | 2.68 | 1.497 / 81.61 | asphere |
| 19 | 95.345 | 0.25 | air | asphere |
| 20 | 21.865 | 2.78 | 1.7859 / 44.20 |  |
| 21 | 16.804 | 2.01 | air |  |
| 22 | 19.595 | 2.27 | 1.59551 / 39.24 |  |
| 23 | 21.012 | 5.1 | air |  |
| 24 | -73.182 | 1.78 | 1.53366 / 55.96 | asphere |
| 25 | -15 | 1.15 | air | asphere |
| 26 | -14.873 | 2.5 | 1.53366 / 55.96 | asphere |
| 27 | 17.238 | 3 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 29 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 4.75413E-05 | -1.37198E-07 | 0 |
| 6 | -0.789 | 1.96241E-04 | 6.37208E-07 | 0 |
| 13 | 0 | -1.03779E-04 | -5.55608E-07 | 0 |
| 14 | -0.251 | 1.73339E-06 | 3.53019E-07 | 0 |
| 18 | 0 | -1.09187E-04 | 1.15659E-06 | 0 |
| 19 | 0 | -2.12928E-04 | 8.43884E-07 | 0 |
| 24 | 0 | -7.02693E-04 | 0 | 0 |
| 25 | 0 | 4.70862E-04 | 0 | 0 |
| 26 | 0 | 6.07403E-04 | -4.82564E-06 | 0 |
| 27 | 0 | -5.72039E-04 | 3.62103E-06 | -2.75557E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.3 | mm | 0.117 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.4 |  | 0.008 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
