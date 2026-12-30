# Microscope objective for a close object, 12 elements, 9.31 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-38
- source: US9151937B2
- example: TABLE-US-00038 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.31
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 9.31 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20.9986 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.656 | 3.69 | 1.84666 / 23.77 | element 1 |
| 2 | -17.011 | 0.3 | air | conic |
| 3 | -16.943 | 0.7 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 15.231 | 0.3 | air | asphere |
| 5 | 12.554 | 5.18 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -22.778 | 0.1 | air |  |
| 7 | 19.262 | 4.38 | 1.49700 / 81.61 | element 4 |
| 8 | -14.960 | 0.3 | air | asphere |
| 9 | 23.487 | 2.73 | 1.61800 / 63.33 | element 5 |
| 10 | -17.685 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 9.522 | 1.44 | air |  |
| 12 | infinity | 0.85 | air | stop |
| 13 | -38.910 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 6.507 | 2.02 | 1.61800 / 63.33 | element 8 |
| 15 | 13.505 | 1.43 | air |  |
| 16 | 14.532 | 8.57 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 57.509 | 0.41 | air | asphere |
| 18 | 13.489 | 4.45 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -401.830 | 1.74 | air | asphere |
| 20 | 15.589 | 3.51 | 1.63490 / 23.88 | element 11, asphere |
| 21 | -58.753 | 4.86 | air | asphere |
| 22 | -7.832 | 1.58 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 15.936 | 2.94 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -2.652 | 0 |
| 3 | 0 | -1.4766E-05 |
| 4 | 0 | -1.0018E-04 |
| 5 | -0.298 | -1.23946E-04 |
| 8 | -4.494 | 1.28557E-05 |
| 16 | -0.579 | 1.96708E-04 |
| 17 | 0 | 1.64979E-04 |
| 18 | 0 | 2.23578E-04 |
| 19 | 0 | 1.34637E-04 |
| 20 | -3.507 | 3.22843E-04 |
| 21 | 0 | 3.61442E-04 |
| 22 | 0 | -5.63782E-04 |
| 23 | 0 | -1.15728E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.31 | mm | 0.0372 | printed | TABLE-US-00038 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00038 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.35 | mm | 0.0921 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -13.63 | mm | 0.0818 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 17.12 | mm | 0.103 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 17.69 | mm | 0.106 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 16.75 | mm | 0.101 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -8.5 | mm | 0.051 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -7.69 | mm | 0.0461 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 18.3 | mm | 0.11 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 36.7 | mm | 0.22 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 26.35 | mm | 0.158 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 19.77 | mm | 0.119 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -9.62 | mm | 0.0577 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.55, 0.2 and 0.17
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 21 mm, object height 3.7
  mm, diameter of the stop 6.9 mm, greatest angle of a central ray at the image 15.64 degrees. This
  file gives 21.00, 3.70, 6.93 (filled by the rays at the printed numerical aperture) and 15.6.
