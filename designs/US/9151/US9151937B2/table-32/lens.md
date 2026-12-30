# Microscope objective for a close object, 11 elements, 10.51 mm, magnification 2, NA 0.23

- lens: US9151937B2/table-32
- source: US9151937B2
- example: TABLE-US-00032 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.51
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 10.51 mm, the magnification
-2 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 25.0495 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.23.
- Field: object heights up to 2.46.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.031 | 1.98 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 33.383 | 0.3 | air | asphere |
| 3 | 14.122 | 2.63 | 1.49700 / 81.61 | element 2, asphere |
| 4 | 112.900 | 0.1 | air |  |
| 5 | 10.797 | 2.81 | 1.49700 / 81.61 | element 3 |
| 6 | 43.886 | 0.22 | air | asphere |
| 7 | 23.680 | 2.64 | 1.61800 / 63.33 | element 4 |
| 8 | -13.093 | 0.7 | 1.72047 / 34.71 | element 5 |
| 9 | 24.412 | 0.49 | air |  |
| 10 | infinity | -0.33 | air | stop |
| 11 | 21.319 | 0.72 | 1.90366 / 31.32 | element 6 |
| 12 | 5.225 | 2.41 | 1.61800 / 63.33 | element 7 |
| 13 | 10.578 | 0.1 | air |  |
| 14 | 7.000 | 3.27 | 1.49700 / 81.61 | element 8, asphere |
| 15 | 8.979 | 9.72 | air | asphere |
| 16 | 11.132 | 4.18 | 1.58364 / 30.30 | element 9, asphere |
| 17 | -33.189 | 2.46 | air | asphere |
| 18 | -6.616 | 0.73 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 19.087 | 5.41 | air | asphere |
| 20 | -10.000 | 1.47 | 1.53368 / 55.90 | element 11, asphere |
| 21 | -8.861 | 2.27 | air | asphere |
| 22 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 6.50944E-05 | 0 |
| 2 | 0 | 5.45929E-05 | 0 |
| 3 | 0.635 | -3.35884E-05 | 0 |
| 6 | 0 | 1.78338E-04 | 0 |
| 14 | -0.579 | -1.6308E-07 | 0 |
| 15 | 0 | 7.02281E-08 | 0 |
| 16 | 0 | -2.61423E-04 | 0 |
| 17 | 0 | -6.18829E-04 | 0 |
| 18 | 0 | 4.05381E-10 | 0 |
| 19 | 0 | -6.67366E-10 | 0 |
| 20 | 0 | 3.2197E-10 | 0 |
| 21 | 0 | 2.90162E-04 | -7.28026E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.51 | mm | 0.042 | printed | TABLE-US-00032 or the text next to it |
| m | magnification |  | -2 |  | 0.008 | printed | TABLE-US-00032 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 43.72 | mm | 0.262 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 32.19 | mm | 0.193 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 28.02 | mm | 0.168 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 14.03 | mm | 0.0842 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -11.74 | mm | 0.0704 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -7.83 | mm | 0.047 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 14.26 | mm | 0.0856 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 41.26 | mm | 0.248 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 14.8 | mm | 0.0888 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -9.79 | mm | 0.0587 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 100.51 | mm | 0.603 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.3, 3.43 and 0.61
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 25.04 mm, object height
  2.5 mm, diameter of the stop 8.46 mm, greatest angle of a central ray at the image 12.08 degrees.
  This file gives 25.05, 2.46, 8.49 (filled by the rays at the printed numerical aperture) and 12.1.
