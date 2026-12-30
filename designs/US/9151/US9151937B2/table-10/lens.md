# Microscope objective for a close object, 10 elements, 9.35 mm, magnification 1.03, NA 0.15

- lens: US9151937B2/table-10
- source: US9151937B2
- example: TABLE-US-00010 in text.md
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.35
- numerical_aperture: 0.15
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 10 elements. The focal length is 9.35 mm, the magnification
-1.03 and the numerical aperture on the side of the object 0.15.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 24.9935 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.15.
- Field: object heights up to 4.7767.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.000 | 3.29 | 1.49700 / 81.61 | element 1 |
| 2 | -27.197 | 0.4 | air |  |
| 3 | 12.782 | 3.47 | 1.49700 / 81.61 | element 2 |
| 4 | 186.607 | 0.99 | air | asphere |
| 5 | 10.290 | 3.5 | 1.61800 / 63.33 | element 3 |
| 6 | -17.388 | 0.86 | 1.72047 / 34.71 | element 4 |
| 7 | 6.090 | 1.02 | air |  |
| 8 | infinity | 0.75 | air | stop |
| 9 | -12.294 | 0.7 | 1.90366 / 31.32 | element 5 |
| 10 | -69.652 | 1.69 | 1.61800 / 63.33 | element 6 |
| 11 | -20.000 | 0.1 | air |  |
| 12 | 8.145 | 3.21 | 1.49700 / 81.61 | element 7 |
| 13 | -15.000 | 0.95 | 1.51742 / 52.43 | element 8 |
| 14 | 11.934 | 0.72 | air |  |
| 15 | 12.723 | 2.63 | 1.58364 / 30.30 | element 9, asphere |
| 16 | -12.612 | 5.7 | air | asphere |
| 17 | -5.132 | 0.73 | 1.53368 / 55.90 | element 10, asphere |
| 18 | -59.830 | 3.7 | air | asphere |
| 19 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 20 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 9.03821E-05 | 0 |
| 15 | 0 | -1.16458E-04 | 0 |
| 16 | 0 | 3.05202E-04 | 0 |
| 17 | 0 | 4.25245E-04 | 0 |
| 18 | 0 | -8.51966E-04 | -6.89946E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.35 | mm | 0.0374 | printed | TABLE-US-00010 or the text next to it |
| m | magnification |  | -1.03 |  | 0.0041 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 23.74 | mm | 0.142 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 27.43 | mm | 0.165 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 10.99 | mm | 0.0659 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | -6.17 | mm | 0.037 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -16.62 | mm | 0.0997 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | 44.82 | mm | 0.269 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 11.13 | mm | 0.0668 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | -12.69 | mm | 0.0761 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 11.28 | mm | 0.0677 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -10.57 | mm | 0.0634 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.79, 1.32 and 0.33
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 25 mm, object height 4.8
  mm, diameter of the stop 4.73 mm, greatest angle of a central ray at the image 20.47 degrees. This
  file gives 24.99, 4.78, 4.68 (filled by the rays at the printed numerical aperture) and 20.5.
