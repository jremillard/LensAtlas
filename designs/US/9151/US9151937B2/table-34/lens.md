# Microscope objective for a close object, 13 elements, 6.71 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-34
- source: US9151937B2
- example: TABLE-US-00034 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.71
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 6.71 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.1619 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.333 | 3.43 | 1.84666 / 23.77 | element 1 |
| 2 | -17.121 | 0.96 | air | conic |
| 3 | -13.803 | 0.88 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 13.612 | 0.11 | air | asphere |
| 5 | 11.200 | 3.75 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -27.595 | 0.1 | air |  |
| 7 | 15.356 | 3.57 | 1.49700 / 81.61 | element 4 |
| 8 | -16.003 | 0.1 | air | asphere |
| 9 | 17.504 | 2.87 | 1.61800 / 63.33 | element 5 |
| 10 | -11.810 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 8.524 | 0.97 | air |  |
| 12 | infinity | 0.56 | air | stop |
| 13 | -53.831 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 6.850 | 2.02 | 1.61800 / 63.33 | element 8 |
| 15 | 23.795 | 2.48 | air |  |
| 16 | 16.577 | 4.5 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -46.561 | 1.38 | air | asphere |
| 18 | 20.918 | 2.44 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 198.692 | 2.3 | air | asphere |
| 20 | 15.525 | 2.93 | 1.63490 / 23.88 | element 11, asphere |
| 21 | -50.829 | 5.23 | air | asphere |
| 22 | -9.522 | 0.71 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 17.577 | 1.58 | air | asphere |
| 24 | -21.349 | 0.92 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 27.363 | 0.66 | air | asphere |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -3.179 | 0 |
| 3 | 0 | 7.36835E-05 |
| 4 | 0 | -1.21732E-04 |
| 5 | -0.072 | -1.81623E-04 |
| 8 | -6.612 | 3.4956E-05 |
| 16 | -0.579 | 1.35029E-04 |
| 17 | 0 | 2.51766E-04 |
| 18 | 0 | 2.91305E-04 |
| 19 | 0 | 6.43367E-05 |
| 20 | -1.062 | 1.69562E-04 |
| 21 | 0 | 2.5893E-04 |
| 22 | 0 | -4.19918E-04 |
| 23 | 0 | -1.49907E-04 |
| 24 | 0 | 1.57977E-04 |
| 25 | 0 | -4.67783E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.71 | mm | 0.0268 | printed | TABLE-US-00034 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00034 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.37 | mm | 0.0802 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -11.61 | mm | 0.0697 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 16.56 | mm | 0.0994 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 16.39 | mm | 0.0983 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 11.85 | mm | 0.0711 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -6.77 | mm | 0.0406 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -8.39 | mm | 0.0503 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 14.89 | mm | 0.0893 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 25.19 | mm | 0.151 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 46.83 | mm | 0.281 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 19.06 | mm | 0.114 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -11.47 | mm | 0.0688 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -22.33 | mm | 0.134 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.68, 0.04 and 0.18
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 16.17 mm, object height
  3.7 mm, diameter of the stop 5.88 mm, greatest angle of a central ray at the image 25 degrees.
  This file gives 16.16, 3.70, 5.96 (filled by the rays at the printed numerical aperture) and 25.1.
