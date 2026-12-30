# Microscope objective for a close object, 12 elements, 15.97 mm, magnification 1.4, NA 0.17

- lens: US9151937B2/table-53
- source: US9151937B2
- example: TABLE-US-00053 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.97
- numerical_aperture: 0.17
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 15.97 mm, the magnification
-1.4 and the numerical aperture on the side of the object 0.17.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 31.0672 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.17.
- Field: object heights up to 3.5143.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.275 | 2.7 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -30.659 | 2.3 | air | asphere |
| 3 | -17.537 | 2.26 | 1.65412 / 39.68 | element 2 |
| 4 | 35.866 | 0.35 | air |  |
| 5 | 27.673 | 3.95 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -17.104 | 0.1 | air |  |
| 7 | 9.747 | 3.94 | 1.49700 / 81.61 | element 4 |
| 8 | 162.593 | 0.1 | air | asphere |
| 9 | 24.099 | 3.09 | 1.61800 / 63.33 | element 5 |
| 10 | -26.964 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 12.683 | 0.88 | air |  |
| 12 | infinity | 0.07 | air | stop |
| 13 | 64.816 | 0.7 | 1.90366 / 31.32 | element 7 |
| 14 | 7.829 | 1.84 | 1.61800 / 63.33 | element 8 |
| 15 | 10.768 | 0.1 | air |  |
| 16 | 6.611 | 3.23 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -21.476 | 1.33 | air | asphere |
| 18 | -267.827 | 0.7 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 6.489 | 6.45 | air | asphere |
| 20 | 23.224 | 3.31 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -9.742 | 3.29 | air | asphere |
| 22 | -7.668 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 185.012 | 13.2 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 9.37043E-05 | 0 |
| 2 | 0 | 8.05222E-05 | 0 |
| 5 | 0.415 | 9.29789E-06 | 0 |
| 8 | 0 | 1.46231E-04 | 0 |
| 16 | -0.579 | -1.60507E-04 | 0 |
| 17 | 0 | 1.24501E-04 | 0 |
| 18 | 0 | -1.08756E-04 | 0 |
| 19 | 0 | -6.99654E-04 | 0 |
| 20 | 0 | -3.08028E-04 | 0 |
| 21 | 0 | -1.14935E-04 | 0 |
| 22 | 0 | -6.5385E-04 | 0 |
| 23 | 0 | -9.34773E-04 | 6.44915E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.97 | mm | 0.0639 | printed | TABLE-US-00053 or the text next to it |
| m | magnification |  | -1.4 |  | 0.0056 | printed | TABLE-US-00053 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 25.52 | mm | 0.153 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -17.71 | mm | 0.106 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 21.91 | mm | 0.131 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 20.68 | mm | 0.124 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 21.08 | mm | 0.126 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -11.88 | mm | 0.0713 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -9.91 | mm | 0.0595 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 37.46 | mm | 0.225 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 10.57 | mm | 0.0634 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -12.74 | mm | 0.0764 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 12.21 | mm | 0.0733 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -13.78 | mm | 0.0827 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.3, 0.03 and 0.36
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 31.04 mm, object height
  3.5 mm, diameter of the stop 8.06 mm, greatest angle of a central ray at the image 9.64 degrees.
  This file gives 31.07, 3.51, 8.10 (filled by the rays at the printed numerical aperture) and 9.7.
