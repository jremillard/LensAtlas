# Imaging lens for near objects, 10 elements, 13.1 mm

- lens: US10162163B2/example-22
- source: US10162163B2
- example: Example 22, in text.md
- type: macro lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.1
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 10 elements with 6 aspheric surfaces. The focal length is 13.1 mm. It images an
object 17.9 mm in front of it with a magnification of -0.81. The numerical aperture on the side of
the object is 0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 17.9 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.18.
- Field: image heights up to 4.92.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.075 | 4.41 | 1.8086 / 40.42 |  |
| 2 | -41.203 | 0.74 | air |  |
| 3 | 93.85 | 2.85 | 1.497 / 81.61 |  |
| 4 | -27.831 | 5.97 | air | asphere |
| 5 | 11.037 | 3.94 | 1.618 / 63.33 |  |
| 6 | -17.959 | 1.01 | 1.71736 / 29.52 |  |
| 7 | 9.255 | 1.71 | air |  |
| 8 | infinity | 1.13 | air | stop |
| 9 | -7.786 | 1.5 | 1.62588 / 35.70 |  |
| 10 | 14.384 | 3.5 | 1.6779 / 55.34 |  |
| 11 | -14.292 | 0.1 | air |  |
| 12 | 11.464 | 4.37 | 1.497 / 81.61 | asphere |
| 13 | -15.725 | 2.08 | air | asphere |
| 14 | 20.07 | 4.27 | 1.76182 / 26.52 |  |
| 15 | -66.782 | 0.88 | air |  |
| 16 | -32.952 | 1.53 | 1.53368 / 55.90 |  |
| 17 | -30.112 | 1.68 | air | asphere |
| 18 | -7.257 | 0.7 | 1.53368 / 55.90 | asphere |
| 19 | 15.178 | 3 | air | asphere |
| 20 | infinity | 0.3 | 1.5164 / 65.06 | plane plate |
| 21 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 4.08312E-05 | -1.88966E-08 |
| 12 | -0.579 | -2.47611E-05 | 2.78355E-07 |
| 13 | 0 | 1.52112E-04 | -1.20062E-07 |
| 17 | 0 | -1.03934E-04 | 2.50226E-06 |
| 18 | 0 | 3.08242E-04 | 7.28592E-06 |
| 19 | 0 | -2.23467E-04 | 2.738E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.1 | mm | 0.0524 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.81 |  | 0.0162 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
