# Imaging lens for near objects, 14 elements, 45.88 mm

- lens: US10162163B2/example-6
- source: US10162163B2
- example: Example 6, in text.md
- type: macro lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 45.88
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 14 elements with 10 aspheric surfaces. The focal length is 45.88 mm. It images an
object 70.0 mm in front of it with a magnification of -0.4. The numerical aperture on the side of
the object is 0.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 70 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.05.
- Field: image heights up to 20.18.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1574.091 | 15.27 | 1.73077 / 40.51 |  |
| 2 | -188.507 | 1.5 | air |  |
| 3 | -66763.325 | 12.08 | 1.62041 / 60.29 |  |
| 4 | -154.464 | 55.5 | air |  |
| 5 | -32.334 | 1.52 | 1.5836 / 30.33 | asphere |
| 6 | 113.928 | 6.45 | air | asphere |
| 7 | 58.638 | 5.37 | 1.497 / 81.61 |  |
| 8 | -55.039 | 11.66 | air |  |
| 9 | 96.85 | 3.32 | 1.84666 / 23.78 |  |
| 10 | -62.731 | 1.75 | 1.72047 / 34.71 |  |
| 11 | 34.937 | 1.31 | air |  |
| 12 | infinity | 0.97 | air | stop |
| 13 | 28.847 | 4.81 | 1.53366 / 55.96 | asphere |
| 14 | -32.529 | 0.1 | air | asphere |
| 15 | -57.29 | 3.42 | 1.72047 / 34.71 |  |
| 16 | 27.067 | 4.5 | 1.618 / 63.33 |  |
| 17 | 510.324 | 0.1 | air |  |
| 18 | 83.849 | 4.32 | 1.497 / 81.61 | asphere |
| 19 | -62.852 | 1.44 | air | asphere |
| 20 | 23.697 | 5.27 | 1.72 / 43.69 |  |
| 21 | 113.073 | 1.19 | air |  |
| 22 | 102.126 | 1.65 | 1.58313 / 59.38 |  |
| 23 | 16.6 | 11.6 | air |  |
| 24 | -275.425 | 3.98 | 1.53366 / 55.96 | asphere |
| 25 | -79.53 | 11.13 | air | asphere |
| 26 | -20.965 | 5 | 1.53366 / 55.96 | asphere |
| 27 | -1581.442 | 3.39 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 29 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 8.30055E-06 | -5.54126E-09 | 0 |
| 6 | 0 | 1.53178E-05 | 1.08291E-10 | 0 |
| 13 | 0 | -9.32884E-06 | 1.18578E-09 | 0 |
| 14 | -1.053 | 4.08045E-06 | 4.95261E-11 | 0 |
| 18 | -18.602 | 2.87116E-06 | -4.65144E-09 | 0 |
| 19 | 0 | -9.57505E-06 | 4.22772E-10 | 0 |
| 24 | 0 | -6.32628E-06 | 0 | 0 |
| 25 | 0 | 4.60539E-06 | 0 | 0 |
| 26 | 0.232 | 2.93882E-05 | -1.18611E-08 | 0 |
| 27 | 0 | -1.9689E-05 | 3.44237E-09 | -7.42664E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.88 | mm | 0.184 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.4 |  | 0.008 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
