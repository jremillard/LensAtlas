# Microscope objective for a close object, 12 elements, 8.38 mm, magnification 1.6, NA 0.2

- lens: US9151937B2/table-57
- source: US9151937B2
- example: TABLE-US-00057 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.38
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 8.38 mm, the magnification
-1.6 and the numerical aperture on the side of the object 0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written the way of the patent: as a layer without thickness and with the
  index 1001.00000 and the Abbe number -3.45 (Sweatt model). The small difference of the two radii
  gives its power.

## System

- Object at a distance of 24.0128 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.2.
- Field: object heights up to 3.075.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.849 | 2.81 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 24.251 | 1.16 | air | asphere |
| 3 | 11.029 | 2.65 | 1.49700 / 81.61 | element 2, asphere |
| 4 | -159.692 | 0.1 | air |  |
| 5 | 24.766 | 1.11 | 1.60999 / 27.48 | element 3 |
| 6 | 25.004 | 0 | 1001.00000 / -3.45 | diffractive layer |
| 7 | 25.005 | 0.2 | 1.63762 / 34.21 | element 4 |
| 8 | 24.343 | 0.11 | air |  |
| 9 | 16.634 | 2.86 | 1.61800 / 63.33 | element 5 |
| 10 | -14.550 | 0.72 | 1.72047 / 34.71 | element 6 |
| 11 | 28.345 | 0.47 | air |  |
| 12 | infinity | -0.05 | air | stop |
| 13 | 28.631 | 0.72 | 1.90366 / 31.32 | element 7 |
| 14 | 6.286 | 1.64 | 1.61800 / 63.33 | element 8 |
| 15 | 14.078 | 5.35 | air |  |
| 16 | 7.582 | 3.02 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 14.928 | 8 | air | asphere |
| 18 | 15.671 | 3.78 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -20.144 | 1.79 | air | asphere |
| 20 | -10.482 | 0.7 | 1.49700 / 81.61 | element 11, asphere |
| 21 | 8.846 | 3.5 | air | asphere |
| 22 | 13.317 | 2.28 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 9.855 | 2.7 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.89575E-05 | 0 |
| 2 | 0 | 2.05342E-05 | 0 |
| 3 | -1.001 | -2.79051E-05 | 0 |
| 16 | -0.579 | -9.97074E-05 | 0 |
| 17 | 0 | 4.56155E-05 | 0 |
| 18 | 0 | -1.55616E-04 | 0 |
| 19 | 0 | -9.53455E-05 | 0 |
| 20 | 0 | 6.03104E-05 | 0 |
| 21 | 0 | 5.76196E-05 | 0 |
| 22 | 0 | 5.52326E-05 | 0 |
| 23 | 0 | -1.67453E-04 | -3.57134E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.38 | mm | 0.0335 | printed | TABLE-US-00057 or the text next to it |
| m | magnification |  | -1.6 |  | 0.017 | printed | TABLE-US-00057 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 17.4, 5.68 and 1.07 micrometers.
- The power of the diffractive layer hangs on the third decimal of its two radii, which the patent
  rounds. The focal length is 8.38 as printed, 8.225 with the layer as printed and 8.393 without it. So
  the true power of the layer is not known exactly.
