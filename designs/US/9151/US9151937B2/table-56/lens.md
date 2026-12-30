# Microscope objective for a close object, 13 elements, 7.78 mm, magnification 1.56, NA 0.2

- lens: US9151937B2/table-56
- source: US9151937B2
- example: TABLE-US-00056 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.78
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 7.78 mm, the magnification
-1.56 and the numerical aperture on the side of the object 0.2.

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

- Object at a distance of 25.0154 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.2.
- Field: object heights up to 3.1538.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.916 | 1.51 | 1.60999 / 27.48 | element 1 |
| 2 | 44.302 | 0 | 1001.00000 / -3.45 | diffractive layer |
| 3 | 44.303 | 0.2 | 1.63762 / 34.21 | element 2 |
| 4 | 44.214 | 0.75 | air |  |
| 5 | 11.892 | 4.5 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -75.023 | 0.1 | air |  |
| 7 | 16.979 | 2.78 | 1.49700 / 81.61 | element 4 |
| 8 | 35.199 | 0.71 | air | asphere |
| 9 | 19.063 | 2.75 | 1.61800 / 63.33 | element 5 |
| 10 | -18.581 | 0.77 | 1.72047 / 34.71 | element 6 |
| 11 | 33.626 | 1.26 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 29.197 | 0.83 | 1.90366 / 31.32 | element 7 |
| 14 | 5.383 | 1.47 | 1.61800 / 63.33 | element 8 |
| 15 | 9.288 | 0.91 | air |  |
| 16 | 6.872 | 3.01 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 12.602 | 1.91 | air | asphere |
| 18 | -9.053 | 3.06 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -10.553 | 0.91 | air | asphere |
| 20 | 12.072 | 3.9 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -24.825 | 1.94 | air | asphere |
| 22 | -19.526 | 1.01 | 1.49700 / 81.61 | element 12, asphere |
| 23 | 11.127 | 7.48 | air | asphere |
| 24 | -59.537 | 1.12 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 19.034 | 1.1 | air | asphere |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | -0.513 | -1.39397E-05 | 0 |
| 8 | 0 | 7.69283E-05 | 0 |
| 16 | -0.579 | -1.27245E-04 | 0 |
| 17 | 0 | -2.00147E-04 | 0 |
| 18 | 0 | -1.96482E-04 | 0 |
| 19 | 0 | -5.46173E-07 | 0 |
| 20 | 0 | -4.97701E-05 | 0 |
| 21 | 0 | 5.00869E-05 | 0 |
| 22 | 0 | -1.31586E-04 | 0 |
| 23 | 0 | -1.81687E-04 | 0 |
| 24 | 0 | -3.30547E-04 | 0 |
| 25 | 0 | -3.69284E-04 | -2.84789E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.78 | mm | 0.0311 | printed | TABLE-US-00056 or the text next to it |
| m | magnification |  | -1.56 |  | 0.013 | printed | TABLE-US-00056 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 12.13, 3.91 and 0.75 micrometers.
- The power of the diffractive layer hangs on the third decimal of its two radii, which the patent
  rounds. The focal length is 7.78 as printed, 7.706 with the layer as printed and 7.784 without it. So
  the true power of the layer is not known exactly.
