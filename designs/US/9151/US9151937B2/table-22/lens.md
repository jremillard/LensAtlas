# Microscope objective for a close object, 13 elements, 9.09 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-22
- source: US9151937B2
- example: TABLE-US-00022 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.09
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 9.09 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.001 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.718 | 2.47 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 57.140 | 0.1 | air | asphere |
| 3 | 28.082 | 0.7 | 1.65412 / 39.68 | element 2 |
| 4 | 15.535 | 0.71 | air |  |
| 5 | 16.135 | 3.81 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -111.432 | 0.1 | air |  |
| 7 | 12.560 | 3.28 | 1.49700 / 81.61 | element 4 |
| 8 | 9264.110 | 0.1 | air | asphere |
| 9 | 23.767 | 2.95 | 1.61800 / 63.33 | element 5 |
| 10 | -17.820 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 14.919 | 0.94 | air |  |
| 12 | infinity | -0.22 | air | stop |
| 13 | 36.855 | 0.7 | 1.90366 / 31.32 | element 7 |
| 14 | 6.199 | 2.19 | 1.61800 / 63.33 | element 8 |
| 15 | 13.800 | 0.1 | air |  |
| 16 | 7.064 | 3.86 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -1661.525 | 5.38 | air | asphere |
| 18 | -7.343 | 0.7 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 26.316 | 2.07 | air | asphere |
| 20 | 14.001 | 4.5 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -8.579 | 3.08 | air | asphere |
| 22 | -9.265 | 0.7 | 1.49700 / 81.61 | element 12, asphere |
| 23 | 10.893 | 2.23 | air | asphere |
| 24 | -15.074 | 1.42 | 1.53368 / 55.90 | element 13, asphere |
| 25 | -20.788 | 0.76 | air | asphere |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 4.20748E-06 | 0 |
| 2 | 0 | 1.02174E-05 | 0 |
| 5 | 0.362 | -1.39316E-06 | 0 |
| 8 | 0 | 7.34221E-05 | 0 |
| 16 | -0.579 | -1.11345E-04 | 0 |
| 17 | 0 | -3.9726E-04 | 0 |
| 18 | 0 | 3.14959E-04 | 0 |
| 19 | 0 | 9.18979E-04 | 0 |
| 20 | 0 | -3.01972E-04 | 0 |
| 21 | 0 | 1.22286E-04 | 0 |
| 22 | 0 | 3.61097E-10 | 0 |
| 23 | 0 | -2.33784E-10 | 0 |
| 24 | 0 | 7.88303E-11 | 0 |
| 25 | 0 | -9.83303E-04 | -4.80768E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.09 | mm | 0.0364 | printed | TABLE-US-00022 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 34.51 | mm | 0.207 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -54.36 | mm | 0.326 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 28.64 | mm | 0.172 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 25.3 | mm | 0.152 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 16.94 | mm | 0.102 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -11.17 | mm | 0.067 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -8.34 | mm | 0.05 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 16.41 | mm | 0.0985 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 14.16 | mm | 0.085 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -11.47 | mm | 0.0688 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 9.84 | mm | 0.059 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -9.96 | mm | 0.0598 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -112.48 | mm | 0.675 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 3.55, 0.14 and 0.39
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 30 mm, object height 3.7
  mm, diameter of the stop 9.67 mm, greatest angle of a central ray at the image 14.28 degrees. This
  file gives 30.00, 3.70, 9.71 (filled by the rays at the printed numerical aperture) and 14.3.
