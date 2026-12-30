# Microscope objective for a close object, 11 elements, 5.65 mm, magnification 1.99, NA 0.4

- lens: US9151937B2/table-86
- source: US9151937B2
- example: TABLE-US-00086 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.65
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 5.65 mm, the magnification
-1.99 and the numerical aperture on the side of the object 0.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3.6992 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.4.
- Field: object heights up to 1.1558.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.994 | 0.88 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -8.073 | 0.05 | air | asphere |
| 3 | 6.018 | 1.86 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -20.490 | 0.05 | air | asphere |
| 5 | 3.224 | 2.35 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -12.832 | 0.05 | air | asphere |
| 7 | -29.415 | 1.62 | 1.61800 / 63.33 | element 4 |
| 8 | -3.584 | 0.5 | 1.72047 / 34.71 | element 5 |
| 9 | 8.995 | 0.5 | air |  |
| 10 | infinity | 0.63 | air | stop |
| 11 | -4.307 | 0.5 | 1.72047 / 34.71 | element 6 |
| 12 | 7.428 | 2.35 | 1.61800 / 63.33 | element 7 |
| 13 | -4.986 | 0.05 | air |  |
| 14 | 4.490 | 3.26 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -11.421 | 3.45 | air | asphere |
| 16 | -3.264 | 0.5 | 1.58364 / 30.30 | element 9, asphere |
| 17 | 16.176 | 2.44 | air | asphere |
| 18 | 30.183 | 2.05 | 1.63490 / 23.88 | element 10, asphere |
| 19 | -5.566 | 0.05 | air | asphere |
| 20 | 4.781 | 3.1 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 2.375 | 2 | air | asphere |
| 22 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.628 | 2.212E-03 | -2.31748E-04 | 5.92955E-05 | 0 |
| 2 | -4.147 | 1.98768E-04 | -1.64515E-04 | 1.62766E-05 | 0 |
| 3 | -0.23 | 1.23394E-04 | 5.43421E-06 | 4.73002E-06 | 0 |
| 4 | -128.688 | 2.32019E-05 | 4.04905E-05 | 8.00733E-06 | 0 |
| 5 | -2.606 | -3.31913E-04 | 5.077E-06 | -4.3705E-06 | 0 |
| 6 | 6.614 | -1.77928E-04 | -3.96916E-05 | -5.59983E-07 | 0 |
| 14 | -0.665 | -6.37173E-04 | 3.43918E-06 | -3.68651E-07 | 0 |
| 15 | -0.288 | 6.95438E-05 | -1.77347E-05 | 4.94606E-07 | 0 |
| 16 | -0.71 | 4.67166E-03 | -3.63236E-04 | 1.79484E-05 | 0 |
| 17 | -0.162 | 4.32027E-03 | -4.81582E-05 | 5.13546E-06 | 0 |
| 18 | -0.001 | -2.62657E-04 | -2.72183E-04 | 8.71964E-06 | 1.73439E-07 |
| 19 | 0.002 | -3.81707E-04 | -1.4247E-05 | -2.09683E-06 | 8.8363E-08 |
| 20 | -2.233 | -1.78749E-03 | 1.3814E-04 | 1.79702E-05 | -6.32913E-07 |
| 21 | -0.253 | -1.47421E-02 | 2.6626E-04 | -2.46439E-06 | 3.18446E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.65 | mm | 0.0226 | printed | TABLE-US-00086 or the text next to it |
| m | magnification |  | -1.99 |  | 0.008 | printed | TABLE-US-00086 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.49 | mm | 0.0569 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 7.53 | mm | 0.0452 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 5.45 | mm | 0.0327 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 6.45 | mm | 0.0387 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -3.5 | mm | 0.021 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -3.72 | mm | 0.0223 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 5.2 | mm | 0.0312 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 6.96 | mm | 0.0418 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | -4.61 | mm | 0.0277 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 7.57 | mm | 0.0454 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -16.04 | mm | 0.0962 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.71, 0.36 and 0.53
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 3.7 mm, object height 1.2
  mm, diameter of the stop 4.29 mm, greatest angle of a central ray at the image 10.38 degrees. This
  file gives 3.70, 1.16, 4.31 (filled by the rays at the printed numerical aperture) and 10.5.
