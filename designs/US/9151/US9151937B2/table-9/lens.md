# Microscope objective for a close object, 10 elements, 9.35 mm, magnification 1.05, NA 0.21

- lens: US9151937B2/table-9
- source: US9151937B2
- example: TABLE-US-00009 in text.md
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.35
- numerical_aperture: 0.21
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 10 elements. The focal length is 9.35 mm, the magnification
-1.05 and the numerical aperture on the side of the object 0.21.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.9843 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.21.
- Field: object heights up to 4.6857.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.757 | 4.5 | 1.49700 / 81.61 | element 1 |
| 2 | -20.382 | 0.14 | air |  |
| 3 | -83.898 | 1.15 | 1.53368 / 55.90 | element 2, asphere |
| 4 | 28.935 | 0.15 | air | asphere |
| 5 | 14.657 | 4.68 | 1.49700 / 81.61 | element 3 |
| 6 | -22.520 | 2.49 | air | asphere |
| 7 | 8.244 | 3.9 | 1.61800 / 63.33 | element 4 |
| 8 | -18.524 | 0.7 | 1.72047 / 34.71 | element 5 |
| 9 | 6.509 | 1.16 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | -7.654 | 1.06 | 1.90366 / 31.32 | element 6 |
| 12 | -19.862 | 2.42 | 1.61800 / 63.33 | element 7 |
| 13 | -14.476 | 0.1 | air |  |
| 14 | 10.185 | 4.1 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -13.446 | 0.1 | air | asphere |
| 16 | 22.889 | 3.01 | 1.58364 / 30.30 | element 9, asphere |
| 17 | -29.222 | 5.24 | air | asphere |
| 18 | -6.641 | 0.7 | 1.53368 / 55.90 | element 10, asphere |
| 19 | 16.877 | 3.7 | air | asphere |
| 20 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 21 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -5.08296E-05 | -5.46138E-07 |
| 4 | 0 | 1.91756E-05 | -4.56532E-07 |
| 6 | 0 | 4.28078E-05 | 0 |
| 14 | -0.579 | -5.62366E-07 | 0 |
| 15 | 0 | 1.8442E-04 | 0 |
| 16 | 0 | -4.3324E-05 | 0 |
| 17 | 0 | 1.44611E-04 | 0 |
| 18 | 0 | 2.83534E-04 | 0 |
| 19 | 0 | -7.46747E-04 | 4.74306E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.35 | mm | 0.0374 | printed | TABLE-US-00009 or the text next to it |
| m | magnification |  | -1.05 |  | 0.0042 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 5.11, 0.42 and 0.04 micrometers.
