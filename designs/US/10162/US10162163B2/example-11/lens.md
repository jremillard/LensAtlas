# Imaging lens for near objects, 14 elements, 40.83 mm

- lens: US10162163B2/example-11
- source: US10162163B2
- example: Example 11, in text.md
- type: macro lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 40.83
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 14 elements with 10 aspheric surfaces. The focal length is 40.83 mm. It images an
object 30.0 mm in front of it with a magnification of -0.33. The numerical aperture on the side of
the object is 0.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.08.
- Field: image heights up to 8.31.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1300 | 7.57 | 1.744 / 44.78 |  |
| 2 | -92.94 | 8.95 | air |  |
| 3 | 450.433 | 6.9 | 1.744 / 44.78 |  |
| 4 | -100 | 29.57 | air |  |
| 5 | 30.062 | 1.5 | 1.65844 / 50.88 |  |
| 6 | 19.983 | 4.85 | air |  |
| 7 | -17.168 | 1.54 | 1.68893 / 31.08 | asphere |
| 8 | 29.12 | 3.97 | air | asphere |
| 9 | 138.714 | 4.77 | 1.497 / 81.61 |  |
| 10 | -17.755 | 0.3 | air |  |
| 11 | 688.712 | 4.3 | 1.84666 / 23.78 |  |
| 12 | -18.404 | 1.65 | 1.72047 / 34.71 |  |
| 13 | 49.667 | 1.16 | air |  |
| 14 | infinity | -0.88 | air | stop |
| 15 | 20.588 | 4.47 | 1.53366 / 55.96 | asphere |
| 16 | -51.733 | 0.3 | air | asphere |
| 17 | -130.239 | 1.5 | 1.72047 / 34.71 |  |
| 18 | 17.267 | 6.23 | 1.618 / 63.33 |  |
| 19 | -27.784 | 0.1 | air |  |
| 20 | infinity | 21 | 1.84666 / 23.78 | plane plate |
| 21 | infinity | 0.1 | air |  |
| 22 | 18.93 | 6.15 | 1.497 / 81.61 | asphere |
| 23 | -30.795 | 0.3 | air | asphere |
| 24 | 37.509 | 2.51 | 1.70154 / 41.24 |  |
| 25 | 10.194 | 4.61 | air |  |
| 26 | 65.474 | 4.47 | 1.53366 / 55.96 | asphere |
| 27 | -15 | 1.61 | air | asphere |
| 28 | -14.191 | 1.5 | 1.53366 / 55.96 | asphere |
| 29 | 26.505 | 3 | air | asphere |
| 30 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 31 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -1 | -3.03636E-05 | 2.24632E-07 |
| 8 | -6.356 | 3.47543E-05 | 0 |
| 15 | 0 | -5.567E-06 | 0 |
| 16 | 0.794 | 3.35442E-05 | 0 |
| 22 | 0 | 6.04102E-06 | 0 |
| 23 | 0 | 6.35238E-05 | 0 |
| 26 | 0 | -1.76668E-04 | 0 |
| 27 | 0 | 4.88289E-05 | 0 |
| 28 | 0 | 1.83935E-04 | 0 |
| 29 | 0 | -2.64475E-04 | -3.11887E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.83 | mm | 0.163 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.33 |  | 0.0066 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
