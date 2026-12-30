# Imaging lens for near objects, 14 elements, 44.61 mm

- lens: US10162163B2/example-12
- source: US10162163B2
- example: Example 12, in text.md
- type: macro lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.61
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 14 elements with 10 aspheric surfaces. The focal length is 44.61 mm. It images an
object 50.0 mm in front of it with a magnification of -0.32. The numerical aperture on the side of
the object is 0.07.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.07.
- Field: image heights up to 8.07.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1300 | 7.1 | 1.744 / 44.78 |  |
| 2 | -105.419 | 0.3 | air |  |
| 3 | 140.388 | 7.39 | 1.744 / 44.78 |  |
| 4 | -194.275 | 30.91 | air |  |
| 5 | 30.039 | 4.14 | 1.65844 / 50.88 |  |
| 6 | 28.128 | 4.56 | air |  |
| 7 | -15.258 | 1.5 | 1.68893 / 31.08 | asphere |
| 8 | 18.328 | 3.61 | air | asphere |
| 9 | 31.151 | 5.16 | 1.497 / 81.61 |  |
| 10 | -21.226 | 1.47 | air |  |
| 11 | -145.25 | 4.18 | 1.84666 / 23.78 |  |
| 12 | -16.098 | 1.5 | 1.72047 / 34.71 |  |
| 13 | 80.466 | 0.92 | air |  |
| 14 | infinity | -0.82 | air | stop |
| 15 | 18.401 | 4.16 | 1.53366 / 55.96 | asphere |
| 16 | -87.438 | 0.3 | air | asphere |
| 17 | -154.898 | 1.5 | 1.72047 / 34.71 |  |
| 18 | 16.958 | 5.83 | 1.618 / 63.33 |  |
| 19 | -27.784 | 0.1 | air |  |
| 20 | infinity | 21 | 1.84666 / 23.78 | plane plate |
| 21 | infinity | 0.1 | air |  |
| 22 | 23.425 | 4.91 | 1.497 / 81.61 | asphere |
| 23 | -57.533 | 0.31 | air | asphere |
| 24 | 17.089 | 2.69 | 1.70154 / 41.24 |  |
| 25 | 9.61 | 5.1 | air |  |
| 26 | 114.912 | 4.56 | 1.53366 / 55.96 | asphere |
| 27 | -15 | 0.61 | air | asphere |
| 28 | -14.365 | 1.5 | 1.53366 / 55.96 | asphere |
| 29 | 30.245 | 3 | air | asphere |
| 30 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 31 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -1 | 6.26501E-05 | -5.3585E-08 |
| 8 | -2.84 | 7.35168E-05 | 0 |
| 15 | 0 | -2.09235E-05 | 0 |
| 16 | -86.4 | 2.94789E-05 | 0 |
| 22 | 0 | 4.47741E-05 | 0 |
| 23 | 0 | 7.95877E-05 | 0 |
| 26 | 0 | -1.25123E-04 | 0 |
| 27 | 0 | -1.31313E-05 | 0 |
| 28 | 0 | 2.51968E-05 | 0 |
| 29 | 0 | -2.66681E-04 | -4.98113E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.61 | mm | 0.178 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.32 |  | 0.0064 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
