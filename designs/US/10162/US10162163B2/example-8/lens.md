# Imaging lens for near objects, 14 elements, 57.11 mm

- lens: US10162163B2/example-8
- source: US10162163B2
- example: Example 8, in text.md
- type: macro lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 57.11
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 14 elements with 10 aspheric surfaces. The focal length is 57.11 mm. It images an
object 30.0 mm in front of it with a magnification of -0.33. The numerical aperture on the side of
the object is 0.07.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.07.
- Field: image heights up to 16.67.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.364 | 16.01 | 1.91082 / 35.25 |  |
| 2 | -977.024 | 23.48 | air |  |
| 3 | 259.518 | 7.58 | 1.91082 / 35.25 |  |
| 4 | -1370.022 | 44.07 | air |  |
| 5 | -65.913 | 1 | 1.5836 / 30.33 | asphere |
| 6 | 23.807 | 11.23 | air | asphere |
| 7 | 51.65 | 4.9 | 1.497 / 81.61 |  |
| 8 | -32.981 | 5.65 | air |  |
| 9 | -77.439 | 2.63 | 1.84666 / 23.78 |  |
| 10 | -26.423 | 0.7 | 1.72047 / 34.71 |  |
| 11 | 204.574 | 0.76 | air |  |
| 12 | infinity | -0.46 | air | stop |
| 13 | 49.832 | 4.22 | 1.53366 / 55.96 | asphere |
| 14 | -24.204 | 0.3 | air | asphere |
| 15 | -25.551 | 0.7 | 1.72047 / 34.71 |  |
| 16 | 95.296 | 3.75 | 1.618 / 63.33 |  |
| 17 | -33.299 | 0.1 | air |  |
| 18 | 68.048 | 4.5 | 1.497 / 81.61 | asphere |
| 19 | -67.44 | 1.89 | air | asphere |
| 20 | 24.298 | 4.5 | 1.7859 / 44.20 |  |
| 21 | 38.831 | 1.4 | air |  |
| 22 | 32.697 | 2.01 | 1.59551 / 39.24 |  |
| 23 | 15.131 | 8.33 | air |  |
| 24 | -24.252 | 3.77 | 1.53366 / 55.96 | asphere |
| 25 | -30 | 8.68 | air | asphere |
| 26 | -294.255 | 5 | 1.53366 / 55.96 | asphere |
| 27 | 40.862 | 3 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 29 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | -1.92165E-05 | 1.09278E-08 | 0 |
| 6 | -1.074 | 2.02385E-05 | 2.59222E-08 | 0 |
| 13 | 0 | -1.16004E-06 | -2.51732E-08 | 0 |
| 14 | 0.216 | -1.64308E-06 | 3.04689E-08 | 0 |
| 18 | -8.723 | -2.47687E-05 | -3.20757E-08 | 0 |
| 19 | 0 | -2.25112E-05 | -4.19122E-08 | 0 |
| 24 | 0 | 2.37416E-05 | 0 | 0 |
| 25 | 0 | 4.15526E-05 | 0 | 0 |
| 26 | 0 | -6.91467E-05 | 9.28415E-08 | 0 |
| 27 | 0 | -7.1872E-05 | 4.49954E-08 | 1.5978E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.11 | mm | 0.228 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.33 |  | 0.0066 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
