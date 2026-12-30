# Microscope objective for a close object, 12 elements, 14.41 mm, magnification 1.33, NA 0.2

- lens: US9151937B2/table-51
- source: US9151937B2
- example: TABLE-US-00051 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 14.41
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 14.41 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.8805 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.2.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.290 | 4 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -46.881 | 2.58 | air | asphere |
| 3 | -22.804 | 1.76 | 1.65412 / 39.68 | element 2 |
| 4 | 27.062 | 0.14 | air |  |
| 5 | 18.619 | 5.28 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -19.533 | 0.1 | air |  |
| 7 | 10.604 | 4.45 | 1.49700 / 81.61 | element 4 |
| 8 | 131.823 | 0.1 | air | asphere |
| 9 | 23.442 | 3.28 | 1.61800 / 63.33 | element 5 |
| 10 | -31.030 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 11.383 | 1.2 | air |  |
| 12 | infinity | -0.09 | air | stop |
| 13 | 36.337 | 0.7 | 1.90366 / 31.32 | element 7 |
| 14 | 7.635 | 2.06 | 1.61800 / 63.33 | element 8 |
| 15 | 10.913 | 0.1 | air |  |
| 16 | 6.511 | 4.5 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -24.120 | 1.67 | air | asphere |
| 18 | -46.412 | 0.73 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 6.211 | 4.33 | air | asphere |
| 20 | 16.578 | 3.8 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -8.549 | 2.73 | air | asphere |
| 22 | -9.091 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 18.805 | 10.2 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 5.83731E-05 | 0 |
| 2 | 0 | 5.27684E-05 | 0 |
| 5 | -0.912 | -8.58617E-06 | 0 |
| 8 | 0 | 1.02848E-04 | 0 |
| 16 | -0.579 | -3.17468E-05 | 0 |
| 17 | 0 | -1.40882E-04 | 0 |
| 18 | 0 | -7.46576E-04 | 0 |
| 19 | 0 | -6.42486E-04 | 0 |
| 20 | 0 | -2.69039E-04 | 0 |
| 21 | 0 | 1.54596E-04 | 0 |
| 22 | 0 | 1.2542E-04 | 0 |
| 23 | 0 | -5.64464E-04 | -5.63513E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.41 | mm | 0.0576 | printed | TABLE-US-00051 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00051 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 28.65 | mm | 0.172 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -18.66 | mm | 0.112 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 20.1 | mm | 0.121 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 22.92 | mm | 0.138 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 22.12 | mm | 0.133 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -11.48 | mm | 0.0689 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -10.82 | mm | 0.0649 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 33.16 | mm | 0.199 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 10.85 | mm | 0.0651 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -10.97 | mm | 0.0658 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 10.23 | mm | 0.0614 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -11.38 | mm | 0.0683 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 2.81, 0.33 and 0.2
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 30.9 mm, object height 3.7
  mm, diameter of the stop 9.19 mm, greatest angle of a central ray at the image 11.81 degrees. This
  file gives 30.88, 3.70, 9.22 (filled by the rays at the printed numerical aperture) and 11.9.
