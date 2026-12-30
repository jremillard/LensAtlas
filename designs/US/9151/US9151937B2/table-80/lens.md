# Microscope objective for a close object, 13 elements, 3.72 mm, magnification 2, NA 0.32

- lens: US9151937B2/table-80
- source: US9151937B2
- example: TABLE-US-00080 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.72
- numerical_aperture: 0.32
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 3.72 mm, the magnification -2
and the numerical aperture on the side of the object 0.32.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.4924 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.32.
- Field: object heights up to 1.935.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.006 | 2.23 | 1.53368 / 55.90 | element 1 |
| 2 | -5.643 | 0.1 | air | asphere |
| 3 | 25.874 | 2.62 | 1.84666 / 23.77 | element 2, asphere |
| 4 | -8.470 | 0.46 | air |  |
| 5 | -9.951 | 0.5 | 1.58364 / 30.30 | element 3 |
| 6 | 31.833 | 0.1 | air |  |
| 7 | 15.267 | 2.87 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -7.030 | 0.1 | air | asphere |
| 9 | 11.408 | 2.73 | 1.61800 / 63.33 | element 5 |
| 10 | -5.135 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 5.898 | 1.39 | air |  |
| 12 | infinity | 0.95 | air | stop |
| 13 | -13.978 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 12.361 | 2.62 | 1.61800 / 63.33 | element 8 |
| 15 | -9.042 | 0.05 | air |  |
| 16 | 13.037 | 3.38 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -8.022 | 1.85 | air | asphere |
| 18 | 60.912 | 0.5 | 1.58364 / 30.30 | element 10, asphere |
| 19 | 10.361 | 4.64 | air | asphere |
| 20 | 7.593 | 2.8 | 1.63490 / 23.88 | element 11, asphere |
| 21 | 57.244 | 3.84 | air |  |
| 22 | -9.323 | 0.5 | 1.53368 / 55.90 | element 12 |
| 23 | 402.242 | 1.68 | air |  |
| 24 | -6.000 | 0.5 | 1.53368 / 55.90 | element 13 |
| 25 | 39.607 | 0.9 | air | asphere |
| 26 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 2.35623E-04 | 0 |
| 3 | 0 | -2.82645E-04 | 0 |
| 7 | 0 | -2.81954E-05 | 0 |
| 8 | 0 | 5.97163E-04 | 0 |
| 16 | 0 | -3.21151E-04 | 0 |
| 17 | 0 | 4.81608E-05 | 0 |
| 18 | 0 | 1.49059E-04 | 0 |
| 19 | 0 | -1.11086E-04 | 0 |
| 20 | 0 | -1.48114E-04 | 0 |
| 25 | 0 | -8.65591E-04 | -1.95796E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00080 or the text next to it |
| m | magnification |  | -2 |  | 0.008 | printed | TABLE-US-00080 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -49.08 | mm | 0.294 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 7.81 | mm | 0.0469 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | -12.93 | mm | 0.0776 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 10.12 | mm | 0.0607 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 6.12 | mm | 0.0367 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -3.71 | mm | 0.0223 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -9 | mm | 0.054 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 8.86 | mm | 0.0532 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 10.55 | mm | 0.0633 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -21.47 | mm | 0.129 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 13.49 | mm | 0.0809 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -17.07 | mm | 0.102 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -9.73 | mm | 0.0584 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.86, 0.34 and 0.12
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 2.5 mm, object height 1.9
  mm, diameter of the stop 4.35 mm, greatest angle of a central ray at the image 21.91 degrees. This
  file gives 2.49, 1.94, 4.32 (filled by the rays at the printed numerical aperture) and 21.9.
