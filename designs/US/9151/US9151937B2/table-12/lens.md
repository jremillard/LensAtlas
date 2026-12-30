# Microscope objective for a close object, 11 elements, 7.99 mm, magnification 1.05, NA 0.18

- lens: US9151937B2/table-12
- source: US9151937B2
- example: TABLE-US-00012 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.99
- numerical_aperture: 0.18
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 7.99 mm, the magnification
-1.05 and the numerical aperture on the side of the object 0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 19.9834 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.18.
- Field: object heights up to 4.6857.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.073 | 2.73 | 1.84666 / 23.77 | element 1 |
| 2 | -18.251 | 0.3 | air | conic |
| 3 | -23.375 | 0.5 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 10.401 | 0.3 | air | asphere |
| 5 | 9.515 | 3.87 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -32.363 | 0.1 | air |  |
| 7 | 10.328 | 3.78 | 1.49700 / 81.61 | element 4 |
| 8 | -34.714 | 0.3 | air |  |
| 9 | 10.969 | 2.74 | 1.61800 / 63.33 | element 5 |
| 10 | -26.411 | 0.61 | 1.72047 / 34.71 | element 6 |
| 11 | 5.686 | 1.34 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 15.413 | 0.5 | 1.72047 / 34.71 | element 7 |
| 14 | 9.057 | 1.61 | 1.61800 / 63.33 | element 8 |
| 15 | 9.689 | 1.83 | air |  |
| 16 | 9.565 | 2.26 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 340.758 | 1.7 | air | asphere |
| 18 | 11.503 | 2.38 | 1.63490 / 23.88 | element 10, asphere |
| 19 | 1563.756 | 3.01 | air | asphere |
| 20 | -5.590 | 1.96 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 57.014 | 2.21 | air | asphere |
| 22 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -4.214 | 0 | 0 |
| 3 | 0 | 3.91871E-05 | 3.19948E-08 |
| 4 | 0 | -2.66544E-04 | 4.29908E-08 |
| 5 | -1.434 | -1.94439E-04 | 0 |
| 16 | -0.579 | 2.99389E-04 | 0 |
| 17 | 0 | -1.11526E-04 | 0 |
| 18 | 2.656 | -2.5079E-04 | 0 |
| 19 | 0 | 1.33117E-04 | 0 |
| 20 | 0 | 2.61407E-04 | 0 |
| 21 | 0 | -4.36562E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.99 | mm | 0.032 | printed | TABLE-US-00012 or the text next to it |
| m | magnification |  | -1.05 |  | 0.0042 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 18.32 | mm | 0.11 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -12.27 | mm | 0.0736 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 15.26 | mm | 0.0916 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 16.48 | mm | 0.0989 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 12.9 | mm | 0.0774 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -6.44 | mm | 0.0386 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -31.52 | mm | 0.189 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 114.04 | mm | 0.684 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 19.76 | mm | 0.119 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 18.24 | mm | 0.109 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -9.44 | mm | 0.0566 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 6.11, 0.53 and 0.06
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 20 mm, object height 4.7
  mm, diameter of the stop 5.73 mm, greatest angle of a central ray at the image 24.98 degrees. This
  file gives 19.98, 4.69, 5.23 (filled by the rays at the printed numerical aperture) and 25.0.
