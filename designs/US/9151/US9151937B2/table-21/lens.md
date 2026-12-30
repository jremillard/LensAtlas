# Microscope objective for a close object, 13 elements, 11.95 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-21
- source: US9151937B2
- example: TABLE-US-00021 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.95
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 11.95 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.0007 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.191 | 2.51 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -60.365 | 0.1 | air | asphere |
| 3 | 45.462 | 0.7 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 17.208 | 0.1 | air | asphere |
| 5 | 14.316 | 4.65 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -53.760 | 0.1 | air |  |
| 7 | 23.156 | 3.55 | 1.49700 / 81.61 | element 4 |
| 8 | -23.670 | 0.1 | air | asphere |
| 9 | 22.799 | 2.41 | 1.61800 / 63.33 | element 5 |
| 10 | -29.442 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 7.650 | 1.45 | air |  |
| 12 | infinity | 1.07 | air | stop |
| 13 | -25.486 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 7.699 | 2.32 | 1.61800 / 63.33 | element 8 |
| 15 | 50.679 | 0.1 | air |  |
| 16 | 12.228 | 2.01 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 98.730 | 16.81 | air | asphere |
| 18 | 31.846 | 6.3 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -77.563 | 2.03 | air | asphere |
| 20 | 14.198 | 3.25 | 1.63490 / 23.88 | element 11, asphere |
| 21 | 201.898 | 4.35 | air | asphere |
| 22 | -12.028 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 20.065 | 1.37 | air | asphere |
| 24 | 34.840 | 0.7 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 16.829 | 1.23 | air | asphere |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | -2.9438E-05 |
| 2 | -32.935 | 6.14622E-06 |
| 3 | 0 | -1.75346E-07 |
| 4 | 0 | -4.72517E-05 |
| 5 | -0.524 | -1.41649E-05 |
| 8 | -7.887 | 1.22953E-05 |
| 16 | -0.579 | 2.95007E-05 |
| 17 | 0 | -2.68357E-05 |
| 18 | 0 | 6.31745E-05 |
| 19 | 0 | 1.15528E-04 |
| 20 | 0 | 6.62069E-06 |
| 21 | 0 | -5.81516E-05 |
| 22 | 0 | 1.13853E-04 |
| 23 | 0 | -1.70151E-04 |
| 24 | 0 | -3.46508E-04 |
| 25 | 0 | -8.40323E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.95 | mm | 0.0478 | printed | TABLE-US-00021 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 0.42, 0.41 and 0.3 micrometers.
