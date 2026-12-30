# Imaging lens for near objects, 11 elements, 13.26 mm

- lens: US10162163B2/example-21
- source: US10162163B2
- example: Example 21, in text.md
- type: macro lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.26
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 11 elements with 5 aspheric surfaces. The focal length is 13.26 mm. It images an
object 17.4 mm in front of it with a magnification of -0.8. The numerical aperture on the side of
the object is 0.15.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 17.4 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.15.
- Field: image heights up to 4.92.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.335 | 1 | 1.72503 / 46.41 |  |
| 2 | 14.07 | 3.48 | 1.67117 / 39.75 |  |
| 3 | 99.957 | 2.44 | air |  |
| 4 | 40.804 | 3.54 | 1.497 / 81.61 |  |
| 5 | -18.956 | 9.61 | air | asphere |
| 6 | 11.976 | 3.07 | 1.618 / 63.33 |  |
| 7 | -12.669 | 0.7 | 1.71736 / 29.52 |  |
| 8 | 15.989 | 0.77 | air |  |
| 9 | infinity | 3.12 | air | stop |
| 10 | -13.213 | 2 | 1.61743 / 36.63 |  |
| 11 | 20.439 | 3.5 | 1.65472 / 41.91 |  |
| 12 | -20.352 | 0.91 | air |  |
| 13 | 15.684 | 4.5 | 1.497 / 81.61 | asphere |
| 14 | -19.173 | 0.5 | air | asphere |
| 15 | 18.461 | 4.48 | 1.864 / 40.58 |  |
| 16 | -35.815 | 0.86 | air |  |
| 17 | -47.078 | 0.72 | 1.55923 / 64.00 |  |
| 18 | 16.643 | 2.37 | air |  |
| 19 | -8.191 | 0.7 | 1.53368 / 55.90 | asphere |
| 20 | 14.018 | 3 | air | asphere |
| 21 | infinity | 0.3 | 1.5164 / 65.06 | plane plate |
| 22 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | 6.00125E-05 | 0 |
| 13 | -0.579 | -5.74141E-05 | 0 |
| 14 | 0 | 7.19502E-05 | 0 |
| 19 | 0 | 5.80084E-04 | 0 |
| 20 | 0 | 1.02743E-05 | -9.27668E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.26 | mm | 0.053 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.8 |  | 0.016 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
