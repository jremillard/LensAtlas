# Microscope objective for a close object, 12 elements, 7.87 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-44
- source: US9151937B2
- example: TABLE-US-00044 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.87
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 7.87 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.8554 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.494 | 3.32 | 1.84666 / 23.77 | element 1 |
| 2 | -16.015 | 0.72 | air | conic |
| 3 | -14.579 | 0.71 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 16.856 | 0.41 | air | asphere |
| 5 | 16.777 | 3.81 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -15.718 | 0.1 | air |  |
| 7 | 19.072 | 3.37 | 1.49700 / 81.61 | element 4 |
| 8 | -17.469 | 0.3 | air | asphere |
| 9 | 17.675 | 2.7 | 1.61800 / 63.33 | element 5 |
| 10 | -12.437 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 8.495 | 1.08 | air |  |
| 12 | infinity | 0.82 | air | stop |
| 13 | -14.896 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 10.195 | 1.8 | 1.61800 / 63.33 | element 8 |
| 15 | 27.848 | 1.85 | air |  |
| 16 | 15.325 | 5.04 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -10.454 | 9.6 | air | asphere |
| 18 | 13.414 | 2.88 | 1.63490 / 23.88 | element 10, asphere |
| 19 | 990.845 | 4.74 | air | asphere |
| 20 | -11.800 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 51.656 | 1.21 | air | asphere |
| 22 | -22.343 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 18.755 | 1.2 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -2.354 | 0 |
| 3 | 0 | -1.4173E-05 |
| 4 | 0 | -1.08331E-04 |
| 5 | 0.711 | -2.05079E-04 |
| 8 | -1.019 | 6.63327E-06 |
| 16 | -0.579 | -1.14177E-04 |
| 17 | 0 | 3.77032E-05 |
| 18 | 0.662 | -1.06116E-05 |
| 19 | 0 | 1.38376E-05 |
| 20 | 0 | 3.62602E-06 |
| 21 | 0 | -2.19557E-06 |
| 22 | 0 | 4.13364E-06 |
| 23 | 0 | -2.84367E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.87 | mm | 0.0315 | printed | TABLE-US-00044 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00044 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.54 | mm | 0.0812 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -13.28 | mm | 0.0797 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 16.99 | mm | 0.102 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 18.92 | mm | 0.114 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 12.23 | mm | 0.0734 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -6.91 | mm | 0.0415 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -8.3 | mm | 0.0498 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 25.05 | mm | 0.15 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 13.37 | mm | 0.0802 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 21.39 | mm | 0.128 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -17.93 | mm | 0.108 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -18.99 | mm | 0.114 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.74, 0.13 and 0.12
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 15.85 mm, object height
  3.7 mm, diameter of the stop 5.98 mm, greatest angle of a central ray at the image 25.01 degrees.
  This file gives 15.86, 3.70, 6.01 (filled by the rays at the printed numerical aperture) and 25.2.
