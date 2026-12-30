# Microscope objective for a close object, 12 elements, 10.24 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-33
- source: US9151937B2
- example: TABLE-US-00033 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.24
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 10.24 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.016 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.173 | 2.85 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 44.670 | 0.1 | air | asphere |
| 3 | 22.987 | 0.7 | 1.65412 / 39.68 | element 2 |
| 4 | 13.553 | 0.1 | air |  |
| 5 | 11.056 | 5.41 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -117.884 | 0.1 | air |  |
| 7 | 15.197 | 3.48 | 1.49700 / 81.61 | element 4 |
| 8 | -137.586 | 0.1 | air | asphere |
| 9 | 40.695 | 3.13 | 1.61800 / 63.33 | element 5 |
| 10 | -15.237 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 13.540 | 0.95 | air |  |
| 12 | infinity | -0.41 | air | stop |
| 13 | 21.538 | 0.7 | 1.90366 / 31.32 | element 7 |
| 14 | 6.309 | 2.36 | 1.61800 / 63.33 | element 8 |
| 15 | 11.008 | 0.1 | air |  |
| 16 | 6.948 | 3.38 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -55.578 | 5.87 | air | asphere |
| 18 | -6.796 | 0.7 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 18.459 | 2.11 | air | asphere |
| 20 | 7.634 | 3.91 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -13.003 | 1.75 | air | asphere |
| 22 | -6.810 | 0.7 | 1.49700 / 81.61 | element 12, asphere |
| 23 | 24.381 | 4.54 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -5.73554E-06 | 0 |
| 2 | 0 | -9.15135E-06 | 0 |
| 5 | -0.393 | -2.44007E-05 | 0 |
| 8 | 0 | 6.95514E-05 | 0 |
| 16 | -0.579 | -2.22085E-04 | 0 |
| 17 | 0 | -4.21651E-04 | 0 |
| 18 | 0 | -3.61868E-04 | 0 |
| 19 | 0 | -7.75281E-04 | 0 |
| 20 | 0 | -6.02773E-04 | 0 |
| 21 | 0 | -6.8357E-05 | 0 |
| 22 | 0 | 1.18563E-09 | 0 |
| 23 | 0 | -1.14221E-09 | -1.28369E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.24 | mm | 0.041 | printed | TABLE-US-00033 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 41.25 | mm | 0.247 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -52.01 | mm | 0.312 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 20.63 | mm | 0.124 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 27.75 | mm | 0.167 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 18.33 | mm | 0.11 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -9.85 | mm | 0.0591 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -10.09 | mm | 0.0605 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 20.06 | mm | 0.12 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 12.65 | mm | 0.0759 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -9.9 | mm | 0.0594 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 8.86 | mm | 0.0532 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -10.63 | mm | 0.0638 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.08, 2.03 and 1.02
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 30 mm, object height 3.7
  mm, diameter of the stop 9.19 mm, greatest angle of a central ray at the image 16.48 degrees. This
  file gives 30.02, 3.70, 9.23 (filled by the rays at the printed numerical aperture) and 16.5.
