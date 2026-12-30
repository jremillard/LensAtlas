# Microscope objective for a close object, 12 elements, 6.29 mm, magnification 4.09, NA 0.74

- lens: US9151937B2/table-92
- source: US9151937B2
- example: TABLE-US-00092 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.29
- numerical_aperture: 0.74
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 6.29 mm, the magnification
-4.09 and the numerical aperture on the side of the object 0.74.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1.0009 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.74.
- Field: object heights up to 0.5501.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.000 | 5.49 | 2.00100 / 29.13 | element 1 |
| 2 | -61.066 | 3.34 | 1.84666 / 23.78 | element 2 |
| 3 | -6.934 | 0.1 | air |  |
| 4 | 78.347 | 5.54 | 1.84666 / 23.78 | element 3 |
| 5 | -39.821 | 0.1 | air |  |
| 6 | 11.573 | 2.73 | 1.49700 / 81.61 | element 4 |
| 7 | 43.659 | 0.1 | air |  |
| 8 | 14.320 | 4.05 | 1.69680 / 55.53 | element 5 |
| 9 | -10.443 | 0.5 | 1.72151 / 29.23 | element 6 |
| 10 | 7.760 | 2.8 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 64.900 | 0.5 | 1.84666 / 23.78 | element 7 |
| 13 | 7.618 | 3.08 | 1.59522 / 67.74 | element 8 |
| 14 | -124.496 | 0.1 | air |  |
| 15 | 14.276 | 2.92 | 1.49700 / 81.61 | element 9 |
| 16 | -29.492 | 17.45 | air |  |
| 17 | 35.576 | 8.57 | 1.49700 / 81.61 | element 10 |
| 18 | 10.934 | 6.6 | air |  |
| 19 | 22.042 | 2.17 | 1.84666 / 23.78 | element 11 |
| 20 | -346.488 | 0.1 | air |  |
| 21 | 10.303 | 9 | 2.00100 / 29.13 | element 12 |
| 22 | 5.000 | 4 | air |  |
| 23 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 24 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.29 | mm | 0.0252 | printed | TABLE-US-00092 or the text next to it |
| m | magnification |  | -4.09 |  | 0.016 | printed | TABLE-US-00092 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.63 | mm | 0.0758 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 8.98 | mm | 0.0539 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 31.87 | mm | 0.191 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 30.81 | mm | 0.185 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 9.29 | mm | 0.0557 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -6.1 | mm | 0.0366 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -10.23 | mm | 0.0614 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 12.17 | mm | 0.073 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 19.79 | mm | 0.119 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -35.91 | mm | 0.215 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 24.54 | mm | 0.147 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -64.25 | mm | 0.386 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 5.94, 2.61 and 0.85
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 1 mm, object height 0.5
  mm, diameter of the stop 8.97 mm, greatest angle of a central ray at the image 5.61 degrees. This
  file gives 1.00, 0.55, 8.96 (filled by the rays at the printed numerical aperture) and 5.6.
