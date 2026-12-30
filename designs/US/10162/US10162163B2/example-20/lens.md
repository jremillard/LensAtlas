# Imaging lens for near objects, 14 elements, 17.14 mm

- lens: US10162163B2/example-20
- source: US10162163B2
- example: Example 20, in text.md
- type: macro lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.14
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 14 elements with 12 aspheric surfaces. The focal length is 17.14 mm. It images an
object 17.3 mm in front of it with a magnification of -0.7. The numerical aperture on the side of
the object is 0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 17.3 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.2.
- Field: image heights up to 4.92.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -54.261 | 3.17 | 1.59522 / 67.74 |  |
| 2 | -18.186 | 1 | air |  |
| 3 | 18.851 | 4.02 | 1.7552 / 27.51 |  |
| 4 | -91.514 | 2.75 | air |  |
| 5 | -25.396 | 0.7 | 1.6727 / 32.10 |  |
| 6 | 10.785 | 4.88 | air |  |
| 7 | 53.315 | 3.04 | 1.691 / 54.82 | asphere |
| 8 | -54.764 | 0.1 | air |  |
| 9 | 22.477 | 4.41 | 1.497 / 81.61 |  |
| 10 | -16.111 | 0.1 | air | asphere |
| 11 | 10.609 | 2.67 | 1.65412 / 39.68 |  |
| 12 | -439.195 | 0.7 | 1.72047 / 34.71 |  |
| 13 | 7.839 | 1.47 | air |  |
| 14 | infinity | 1.02 | air | stop |
| 15 | -11.743 | 0.7 | 1.72047 / 34.71 |  |
| 16 | 8.055 | 4.41 | 1.618 / 63.33 |  |
| 17 | -15.206 | 0.3 | air |  |
| 18 | -38.253 | 4.5 | 1.497 / 81.61 | asphere |
| 19 | -13.427 | 2.98 | air | asphere |
| 20 | -48.786 | 4.5 | 1.497 / 81.61 | asphere |
| 21 | -11.803 | 1.24 | air | asphere |
| 22 | 27.742 | 4.5 | 1.7552 / 27.51 | asphere |
| 23 | -66.985 | 0.1 | air | asphere |
| 24 | 25.387 | 2.92 | 1.53368 / 55.90 | asphere |
| 25 | 9.988 | 4.49 | air | asphere |
| 26 | -11.541 | 0.7 | 1.53368 / 55.90 | asphere |
| 27 | 31.354 | 0.93 | air | asphere |
| 28 | infinity | 0.4 | 1.5164 / 65.06 | plane plate |
| 29 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | -1.4354E-05 |
| 10 | -0.973 | -4.39795E-05 |
| 18 | -0.579 | -1.20369E-04 |
| 19 | 0 | 9.76785E-05 |
| 20 | 0 | -3.96436E-07 |
| 21 | 0 | 3.3203E-05 |
| 22 | -4 | 3.54179E-05 |
| 23 | 0 | 2.28057E-05 |
| 24 | 0 | 1.39991E-04 |
| 25 | 0 | 1.19101E-04 |
| 26 | 0 | 9.75033E-05 |
| 27 | 0 | -3.51511E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.14 | mm | 0.0686 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.7 |  | 0.014 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
