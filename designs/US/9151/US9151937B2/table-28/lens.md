# Microscope objective for a close object, 12 elements, 5.39 mm, magnification 1.6, NA 0.4

- lens: US9151937B2/table-28
- source: US9151937B2
- example: TABLE-US-00028 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.39
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 5.39 mm, the magnification
-1.6 and the numerical aperture on the side of the object 0.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.0173 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.4.
- Field: object heights up to 3.075.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.126 | 2.52 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 156.726 | 0.44 | air | asphere |
| 3 | 19.398 | 3.22 | 1.49700 / 81.61 | element 2, asphere |
| 4 | 668.362 | 0.1 | air |  |
| 5 | 22.441 | 4.29 | 1.49700 / 81.61 | element 3 |
| 6 | -18.521 | 0.1 | air | asphere |
| 7 | -32.011 | 3.31 | 1.61800 / 63.33 | element 4 |
| 8 | -10.629 | 0.7 | 1.72047 / 34.71 | element 5 |
| 9 | -32.981 | -0.18 | air |  |
| 10 | infinity | 0.91 | air | stop |
| 11 | -54.468 | 0.7 | 1.90366 / 31.32 | element 6 |
| 12 | 10.084 | 3.88 | 1.61800 / 63.33 | element 7 |
| 13 | -38.832 | 5.09 | air |  |
| 14 | 11.830 | 4.5 | 1.49700 / 81.61 | element 8, asphere |
| 15 | 32.748 | 6.33 | air | asphere |
| 16 | -51.536 | 0.7 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -5076.695 | 1.5 | air | asphere |
| 18 | 16.498 | 4.5 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -18.479 | 2.95 | air | asphere |
| 20 | -13.897 | 0.7 | 1.49700 / 81.61 | element 11, asphere |
| 21 | 14.288 | 2.43 | air | asphere |
| 22 | -9.910 | 0.5 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 19.020 | 1.2 | air | asphere |
| 24 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 4.45476E-05 | 0 |
| 2 | 0 | 4.21609E-05 | 0 |
| 3 | 1.63 | -6.68631E-05 | 0 |
| 6 | 0 | 1.02748E-04 | 0 |
| 14 | -0.579 | -5.95923E-05 | 0 |
| 15 | 0 | -1.92311E-04 | 0 |
| 16 | 0 | -2.60712E-04 | 0 |
| 17 | 0 | 3.61925E-09 | 0 |
| 18 | 0 | 6.14546E-07 | 0 |
| 19 | 0 | 8.97691E-05 | 0 |
| 20 | 0 | 7.96105E-11 | 0 |
| 21 | 0 | 1.79636E-10 | 0 |
| 22 | 0 | 2.08521E-10 | 0 |
| 23 | 0 | -7.36017E-04 | 1.85128E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.39 | mm | 0.0216 | printed | TABLE-US-00028 or the text next to it |
| m | magnification |  | -1.6 |  | 0.0064 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 36.71 | mm | 0.22 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 40.13 | mm | 0.241 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 21.15 | mm | 0.127 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 24.31 | mm | 0.146 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -22.06 | mm | 0.132 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -9.37 | mm | 0.0562 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 13.36 | mm | 0.0802 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 34.78 | mm | 0.209 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | -104.76 | mm | 0.629 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 15.68 | mm | 0.0941 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -14.06 | mm | 0.0844 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -12.14 | mm | 0.0728 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 7.38, 0.14 and 0.45
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 16.02 mm, object height
  3.1 mm, diameter of the stop 13.4 mm, greatest angle of a central ray at the image 24.98 degrees.
  This file gives 16.02, 3.08, 13.45 (filled by the rays at the printed numerical aperture) and
  25.1.
