# Microscope objective for a close object, 12 elements, 7.55 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-45
- source: US9151937B2
- example: TABLE-US-00045 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.55
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 7.55 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.8312 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.956 | 2.98 | 1.84666 / 23.77 | element 1 |
| 2 | -14.732 | 0.57 | air | conic |
| 3 | -12.899 | 0.7 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 43.976 | 0.34 | air | asphere |
| 5 | 33.291 | 3.01 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -17.492 | 0.1 | air |  |
| 7 | 15.494 | 3.16 | 1.49700 / 81.61 | element 4 |
| 8 | -22.742 | 0.3 | air | asphere |
| 9 | 16.979 | 2.57 | 1.61800 / 63.33 | element 5 |
| 10 | -17.660 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 7.386 | 1.26 | air |  |
| 12 | infinity | 0.85 | air | stop |
| 13 | -15.256 | 0.76 | 1.72047 / 34.71 | element 7 |
| 14 | 17.797 | 1.7 | 1.61800 / 63.33 | element 8 |
| 15 | 48.679 | 1.26 | air |  |
| 16 | 14.757 | 3.95 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -9.274 | 14.6 | air | asphere |
| 18 | 12.062 | 2.8 | 1.63490 / 23.88 | element 10, asphere |
| 19 | 97.824 | 2.82 | air | asphere |
| 20 | -17.861 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 237.695 | 1.46 | air | asphere |
| 22 | -11.342 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 17.018 | 1.2 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -2.161 | 0 |
| 3 | 0 | 1.48176E-04 |
| 4 | 0 | 2.73952E-05 |
| 5 | 10.865 | -1.41264E-04 |
| 8 | -1.121 | 5.97656E-05 |
| 16 | -0.579 | -1.45146E-04 |
| 17 | 0 | 5.53442E-05 |
| 18 | 0.704 | -1.2322E-05 |
| 19 | 0 | 4.74431E-06 |
| 20 | 0 | 1.2915E-06 |
| 21 | 0 | 1.11008E-06 |
| 22 | 0 | 2.5906E-06 |
| 23 | 0 | -1.53883E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.55 | mm | 0.0302 | printed | TABLE-US-00045 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00045 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.77 | mm | 0.0886 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -17.01 | mm | 0.102 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 23.54 | mm | 0.141 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 19.07 | mm | 0.114 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 14.42 | mm | 0.0865 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -7.15 | mm | 0.0429 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -11.29 | mm | 0.0677 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 44.46 | mm | 0.267 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 12.12 | mm | 0.0727 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 21.4 | mm | 0.128 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -31.1 | mm | 0.187 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -12.64 | mm | 0.0758 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.39, 0.2 and 0.08
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 15.83 mm, object height
  3.7 mm, diameter of the stop 6.43 mm, greatest angle of a central ray at the image 25.01 degrees.
  This file gives 15.83, 3.70, 6.46 (filled by the rays at the printed numerical aperture) and 25.2.
