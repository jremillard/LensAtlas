# Microscope objective for a close object, 12 elements, 23.68 mm, magnification 3.56, NA 0.81

- lens: US9151937B2/table-72
- source: US9151937B2
- example: TABLE-US-00072 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 23.68
- numerical_aperture: 0.81
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 23.68 mm, the magnification
-3.56 and the numerical aperture on the side of the object 0.81.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.1539 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.81.
- Field: object heights up to 2.2275.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.181 | 28.58 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -56.946 | 0.76 | air | asphere |
| 3 | 61.405 | 21.75 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -75.609 | 1.28 | air | asphere |
| 5 | 31.784 | 13.63 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -109.442 | 0.05 | air | asphere |
| 7 | -131.758 | 11.91 | 1.61800 / 63.33 | element 4 |
| 8 | -32.872 | 1.02 | 1.72047 / 34.71 | element 5 |
| 9 | 118.946 | 2.88 | air |  |
| 10 | infinity | 4.53 | air | stop |
| 11 | -75.872 | 1.04 | 1.72047 / 34.71 | element 6 |
| 12 | 62.232 | 13.45 | 1.61800 / 63.33 | element 7 |
| 13 | -92.209 | 2.29 | air |  |
| 14 | 55.068 | 22.12 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -67.262 | 34.05 | air | asphere |
| 16 | -33.410 | 0.69 | 1.58364 / 30.30 | element 9, asphere |
| 17 | -66.553 | 65.37 | air | asphere |
| 18 | -110.319 | 24.35 | 1.63490 / 23.88 | element 10, asphere |
| 19 | -70.789 | 9.27 | air | asphere |
| 20 | 28.392 | 16.92 | 1.53368 / 55.90 | element 11, asphere |
| 21 | -885.222 | 0.49 | air | asphere |
| 22 | 189.555 | 21.44 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 11.316 | 18.4 | air | asphere |
| 24 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -173.796 | -3.35526E-04 | 1.26109E-05 | -3.73711E-07 | 0 |
| 2 | 5.924 | -1.68456E-05 | 1.61406E-08 | -3.1389E-11 | 0 |
| 3 | -0.972 | -6.35538E-07 | 1.17469E-09 | -2.12993E-13 | 0 |
| 4 | -7.795 | 6.0895E-07 | 2.28598E-09 | -1.15413E-12 | 0 |
| 5 | -2.835 | -1.32987E-06 | -7.65103E-10 | -7.52953E-14 | 0 |
| 6 | 6.75 | -1.65736E-06 | -2.8549E-10 | 1.21681E-12 | 0 |
| 14 | -0.859 | -1.10335E-06 | -2.25718E-10 | 1.30529E-13 | 0 |
| 15 | 0.165 | 3.95032E-08 | -6.71393E-10 | 2.80361E-13 | 0 |
| 16 | -0.459 | 4.57377E-06 | -3.03724E-09 | 9.29938E-13 | 0 |
| 17 | -4.247 | 5.69051E-06 | -4.82179E-09 | 1.67011E-12 | 0 |
| 18 | -63.971 | 1.34636E-06 | -3.87038E-09 | -3.48009E-13 | 1.77701E-15 |
| 19 | -1.377 | -6.47891E-07 | 1.15104E-10 | -1.46999E-12 | 1.56999E-15 |
| 20 | -1.324 | -3.27595E-06 | 5.51173E-09 | -9.45068E-13 | 5.26132E-15 |
| 21 | -1 | 5.09843E-07 | -7.59988E-10 | -3.15984E-12 | 0 |
| 22 | -1 | -1.12247E-06 | -1.43359E-09 | -6.54554E-12 | 0 |
| 23 | -0.877 | -2.88824E-05 | 1.68813E-07 | -5.77452E-10 | 7.15614E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.68 | mm | 0.0947 | printed | TABLE-US-00072 or the text next to it |
| m | magnification |  | -3.56 |  | 0.014 | printed | TABLE-US-00072 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 3.24, 3.19 and 2.82 micrometers.
