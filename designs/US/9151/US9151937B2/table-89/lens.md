# Microscope objective for a close object, 12 elements, 2.62 mm, magnification 8.37, NA 0.95

- lens: US9151937B2/table-89
- source: US9151937B2
- example: TABLE-US-00089 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.62
- numerical_aperture: 0.95
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 2.62 mm, the magnification
-8.37 and the numerical aperture on the side of the object 0.95.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.2064 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.95.
- Field: object heights up to 0.2748.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.138 | 2.14 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -6.198 | 0.05 | air | asphere |
| 3 | 8.105 | 2.22 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -11.185 | 0.05 | air | asphere |
| 5 | 3.574 | 3.37 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -13.843 | 0.05 | air | asphere |
| 7 | -14.787 | 2.55 | 1.61800 / 63.33 | element 4 |
| 8 | -4.610 | 0.53 | 1.72047 / 34.71 | element 5 |
| 9 | 125.202 | 0.12 | air |  |
| 10 | infinity | 0.37 | air | stop |
| 11 | -29.837 | 0.53 | 1.72047 / 34.71 | element 6 |
| 12 | 7.231 | 2.99 | 1.61800 / 63.33 | element 7 |
| 13 | -33.219 | 0.05 | air |  |
| 14 | 7.572 | 2.49 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -27.697 | 0.1 | air | asphere |
| 16 | 33.001 | 3.56 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -10.371 | 2.8 | air | asphere |
| 18 | -4.952 | 1.36 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -14.665 | 3.75 | air | asphere |
| 20 | -17.212 | 2.97 | 1.63490 / 23.88 | element 11, asphere |
| 21 | -7.864 | 0.96 | air | asphere |
| 22 | 3.950 | 4.37 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 1.555 | 3.21 | air | asphere |
| 24 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 11.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -88.989 | -5.99357E-03 | 6.73377E-03 | -4.61378E-03 | 0 |
| 2 | 5.622 | -9.89655E-03 | 8.20507E-04 | -1.50643E-04 | 0 |
| 3 | -1.54 | -4.59246E-04 | 1.09257E-04 | -3.18105E-06 | 0 |
| 4 | -25.93 | 6.83244E-04 | 1.11972E-04 | -2.05324E-06 | 0 |
| 5 | -3.141 | -3.44558E-04 | -5.70704E-06 | -5.53375E-08 | 0 |
| 6 | 7.221 | -9.36274E-04 | -1.66819E-05 | 2.04119E-06 | 0 |
| 14 | -1.09 | -7.88092E-04 | -1.01703E-05 | 3.83265E-07 | 0 |
| 15 | -24.035 | 8.25593E-05 | 1.5339E-06 | -6.89536E-09 | 0 |
| 16 | -3.821 | -3.09218E-05 | 1.81194E-07 | 1.48021E-07 | 0 |
| 17 | -0.514 | 1.71442E-04 | -2.85613E-05 | 5.77601E-07 | 0 |
| 18 | -0.768 | 3.97431E-03 | -1.53083E-04 | 1.20068E-06 | 0 |
| 19 | 0.112 | 3.02336E-03 | -1.24246E-04 | 1.29603E-06 | 0 |
| 20 | -105.496 | 7.78025E-04 | -2.00034E-04 | 6.78493E-06 | -2.0901E-07 |
| 21 | -0.635 | -4.86148E-04 | -4.19913E-07 | -1.09125E-06 | 1.63697E-08 |
| 22 | -1.372 | -4.25916E-03 | 3.29135E-05 | 1.23251E-05 | -3.4489E-07 |
| 23 | -0.921 | -2.47609E-02 | 1.80785E-03 | -2.77502E-05 | -3.48041E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.62 | mm | 0.0105 | printed | TABLE-US-00089 or the text next to it |
| m | magnification |  | -8.37 |  | 0.033 | printed | TABLE-US-00089 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -188.41 | mm | 1.13 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 7.75 | mm | 0.0465 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 6.11 | mm | 0.0367 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 9.89 | mm | 0.0593 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -6.16 | mm | 0.037 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -8.03 | mm | 0.0482 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 9.89 | mm | 0.0593 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 12.25 | mm | 0.0735 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 16.32 | mm | 0.0979 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -13.51 | mm | 0.0811 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 20.3 | mm | 0.122 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -13.18 | mm | 0.0791 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 17.87, 3.45 and 0.38
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 0.21 mm, object height 0.3
  mm, diameter of the stop 8.61 mm, greatest angle of a central ray at the image 6.11 degrees. This
  file gives 0.21, 0.27 and 6.1.
