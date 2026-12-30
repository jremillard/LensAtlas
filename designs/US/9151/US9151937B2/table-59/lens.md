# Microscope objective for a close object, 13 elements, 10.42 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-59
- source: US9151937B2
- example: TABLE-US-00059 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.42
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 10.42 mm, the magnification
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

- Object at a distance of 29.9237 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.101 | 3.18 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 124.650 | 0.3 | air | asphere |
| 3 | 114.152 | 0.7 | 1.62588 / 35.70 | element 2 |
| 4 | 16.412 | 0.3 | air |  |
| 5 | 13.305 | 5.99 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -31.233 | 0.3 | air |  |
| 7 | 17.773 | 3.61 | 1.49700 / 81.61 | element 4 |
| 8 | -77.787 | 0.3 | air | asphere |
| 9 | 40.293 | 3.15 | 1.61800 / 63.33 | element 5 |
| 10 | -16.251 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 16.421 | 1.03 | air |  |
| 12 | infinity | 0.57 | air | stop |
| 13 | -40.907 | 0.7 | 1.90366 / 31.32 | element 7 |
| 14 | 9.293 | 3.1 | 1.61800 / 63.33 | element 8 |
| 15 | -40.883 | 1.32 | air |  |
| 16 | 12.708 | 2.72 | 1.60999 / 27.48 | element 9, asphere |
| 17 | 27.809 | 0 | 1001.00000 / -3.45 | diffractive layer |
| 18 | 27.809 | 0.2 | 1.63762 / 34.21 | element 10 |
| 19 | 27.322 | 6.28 | air | asphere |
| 20 | 28.448 | 1.49 | 1.49700 / 81.61 | element 11, asphere |
| 21 | 12.258 | 7.34 | air | asphere |
| 22 | 10.768 | 3.89 | 1.58364 / 30.30 | element 12, asphere |
| 23 | -26.410 | 3.22 | air | asphere |
| 24 | -9.722 | 0.95 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 10.802 | 3.19 | air | asphere |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.81664E-05 | 0 |
| 2 | 0 | 3.17867E-05 | 0 |
| 5 | -0.472 | -1.54652E-05 | 0 |
| 8 | 0 | 2.7094E-05 | 0 |
| 16 | -0.579 | 5.37723E-05 | 1.28843E-06 |
| 19 | 0 | 7.6413E-05 | 1.59199E-06 |
| 20 | 0 | 2.38574E-05 | 0 |
| 21 | 0 | -5.41581E-05 | 0 |
| 22 | 0 | -9.20996E-05 | 0 |
| 23 | 0 | 1.48765E-05 | 0 |
| 24 | 0 | 2.30798E-04 | 0 |
| 25 | 0 | -1.65854E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.42 | mm | 0.0417 | printed | TABLE-US-00059 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00059 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 2.58, 0.32 and 0.36 micrometers.
- The two radii of the diffractive layer are the same as printed, because the patent rounds them to
  three decimals. So its small power is lost in the table. The focal length is 10.42 as printed and
  10.417 calculated.
