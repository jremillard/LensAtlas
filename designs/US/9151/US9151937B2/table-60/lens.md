# Microscope objective for a close object, 13 elements, 10.62 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-60
- source: US9151937B2
- example: TABLE-US-00060 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.62
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 10.62 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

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

- Object at a distance of 30.0496 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.853 | 3.59 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -228.348 | 0.3 | air | asphere |
| 3 | 34.422 | 0.7 | 1.62588 / 35.70 | element 2 |
| 4 | 14.782 | 0.3 | air |  |
| 5 | 12.104 | 6.41 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -35.889 | 0.3 | air |  |
| 7 | -49.464 | 0.2 | 1.63762 / 34.21 | element 4 |
| 8 | -49.078 | 0 | 1001.00000 / -3.45 | diffractive layer |
| 9 | -49.077 | 0.7 | 1.60999 / 27.48 | element 5 |
| 10 | -60.906 | 0.3 | air |  |
| 11 | 16.056 | 4.14 | 1.61800 / 63.33 | element 6 |
| 12 | -51.065 | 0.7 | 1.72047 / 34.71 | element 7 |
| 13 | 11.329 | 1.5 | air |  |
| 14 | infinity | -0.25 | air | stop |
| 15 | 29.773 | 0.7 | 1.90366 / 31.32 | element 8 |
| 16 | 8.337 | 3.21 | 1.61800 / 63.33 | element 9 |
| 17 | 36.482 | 1.31 | air |  |
| 18 | 10.000 | 3.43 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 108.943 | 5.3 | air | asphere |
| 20 | -760.614 | 0.7 | 1.49700 / 81.61 | element 11, asphere |
| 21 | 12.153 | 8.57 | air | asphere |
| 22 | 10.932 | 4.26 | 1.58364 / 30.30 | element 12, asphere |
| 23 | -46.469 | 4.54 | air | asphere |
| 24 | -10.332 | 0.75 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 15.919 | 2.85 | air | asphere |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 9.77276E-06 | 0 |
| 2 | 0 | 1.67764E-05 | 0 |
| 5 | -0.659 | 1.08105E-05 | 0 |
| 18 | -0.579 | 5.63637E-06 | 5.19107E-07 |
| 19 | 0 | 2.26706E-06 | 6.14099E-07 |
| 20 | 0 | -3.93066E-06 | 0 |
| 21 | 0 | 1.90962E-06 | 0 |
| 22 | 0 | -3.81502E-05 | 0 |
| 23 | 0 | 2.47354E-06 | 0 |
| 24 | 0 | 7.91457E-06 | 1.44833E-06 |
| 25 | 0 | -1.11135E-05 | -2.19459E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.62 | mm | 0.0659 | printed | TABLE-US-00060 or the text next to it |
| m | magnification |  | -1.33 |  | 0.01 | printed | TABLE-US-00060 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 22.54, 6.68 and 1.43 micrometers.
- The power of the diffractive layer hangs on the third decimal of its two radii, which the patent
  rounds. The focal length is 10.62 as printed, 10.609 with the layer as printed and 10.678 without it. So
  the true power of the layer is not known exactly.
