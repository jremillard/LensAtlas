# Microscope objective for a close object, 12 elements, 4.3 mm, magnification 2.55, NA 0.4

- lens: US9151937B2/table-27
- source: US9151937B2
- example: TABLE-US-00027 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.3
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 4.3 mm, the magnification
-2.55 and the numerical aperture on the side of the object 0.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.7995 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.4.
- Field: object heights up to 1.9294.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.661 | 2.32 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -73.499 | 0.43 | air | asphere |
| 3 | 34.183 | 4.48 | 1.49700 / 81.61 | element 2, asphere |
| 4 | -54.877 | 0.1 | air |  |
| 5 | 25.768 | 4 | 1.49700 / 81.61 | element 3 |
| 6 | -15.284 | 0.1 | air | asphere |
| 7 | -32.854 | 2.97 | 1.61800 / 63.33 | element 4 |
| 8 | -10.053 | 0.7 | 1.72047 / 34.71 | element 5 |
| 9 | -46.051 | 0.05 | air |  |
| 10 | infinity | 0.47 | air | stop |
| 11 | 635.573 | 0.7 | 1.90366 / 31.32 | element 6 |
| 12 | 8.195 | 3.1 | 1.61800 / 63.33 | element 7 |
| 13 | 42.918 | 0.1 | air |  |
| 14 | 9.414 | 4.5 | 1.49700 / 81.61 | element 8, asphere |
| 15 | 63.321 | 11.58 | air | asphere |
| 16 | -9.781 | 0.7 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 27.718 | 2.51 | air | asphere |
| 18 | 9.851 | 3.31 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -11.040 | 2.2 | air | asphere |
| 20 | -7.575 | 0.7 | 1.49700 / 81.61 | element 11, asphere |
| 21 | 13.961 | 2.79 | air | asphere |
| 22 | -8.162 | 1.28 | 1.53368 / 55.90 | element 12, asphere |
| 23 | -48.156 | 1.52 | air | asphere |
| 24 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 3.30814E-05 | 0 |
| 2 | 0 | 7.07042E-05 | 0 |
| 3 | 7.049 | 5.92848E-05 | 0 |
| 6 | 0 | 1.66928E-04 | 0 |
| 14 | -0.579 | 1.76892E-05 | 0 |
| 15 | 0 | -1.15869E-04 | 0 |
| 16 | 0 | -1.90405E-04 | 0 |
| 17 | 0 | 4.29668E-08 | 0 |
| 18 | 0 | -1.26564E-04 | 0 |
| 19 | 0 | 2.29008E-04 | 0 |
| 20 | 0 | -5.43091E-12 | 0 |
| 21 | 0 | -1.28275E-10 | 0 |
| 22 | 0 | -4.59881E-11 | 0 |
| 23 | 0 | -1.00347E-03 | -7.29887E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.0172 | printed | TABLE-US-00027 or the text next to it |
| m | magnification |  | -2.55 |  | 0.01 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 28.64 | mm | 0.172 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 43.1 | mm | 0.259 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 19.95 | mm | 0.12 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 22.33 | mm | 0.134 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -18 | mm | 0.108 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -9.19 | mm | 0.0551 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 15.85 | mm | 0.0951 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 21.65 | mm | 0.13 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | -14.46 | mm | 0.0868 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 9.47 | mm | 0.0568 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -9.78 | mm | 0.0587 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -18.62 | mm | 0.112 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 3.83, 1.7 and 0.13
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 15.8 mm, object height 1.9
  mm, diameter of the stop 12.5 mm, greatest angle of a central ray at the image 16.57 degrees. This
  file gives 15.80, 1.93, 12.55 (filled by the rays at the printed numerical aperture) and 16.6.
