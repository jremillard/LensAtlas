# Microscope objective for a close object, 13 elements, 9.83 mm, magnification 2.04, NA 0.4

- lens: US9151937B2/table-93
- source: US9151937B2
- example: TABLE-US-00093 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.83
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 9.83 mm, the magnification
-2.04 and the numerical aperture on the side of the object 0.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4.0077 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.4.
- Field: object heights up to 1.1029.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.032 | 4.92 | 2.00100 / 29.13 | element 1 |
| 2 | 19.088 | 3.27 | 1.90366 / 31.32 | element 2 |
| 3 | -9.704 | 0.1 | air |  |
| 4 | 14.300 | 2.59 | 1.84666 / 23.78 | element 3 |
| 5 | -95.704 | 3.79 | air |  |
| 6 | 13.188 | 2.7 | 1.49700 / 81.61 | element 4 |
| 7 | -11.814 | 1.46 | 1.72916 / 54.68 | element 5 |
| 8 | -10.000 | 0.5 | 1.76182 / 26.52 | element 6 |
| 9 | 9.651 | 1.97 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 57.750 | 0.5 | 1.84666 / 23.78 | element 7 |
| 12 | 7.886 | 2.63 | 1.65160 / 58.55 | element 8 |
| 13 | -15.437 | 0.1 | air |  |
| 14 | 6.898 | 3.22 | 1.49700 / 81.61 | element 9 |
| 15 | -12.109 | 0.76 | air |  |
| 16 | -9.386 | 5 | 1.64394 / 31.87 | element 10 |
| 17 | 6.269 | 4.13 | air |  |
| 18 | 19.105 | 2.59 | 1.96066 / 27.70 | element 11 |
| 19 | -12.400 | 1.79 | air |  |
| 20 | -9.554 | 0.5 | 1.43875 / 94.95 | element 12 |
| 21 | 6.985 | 0.72 | air |  |
| 22 | 7.392 | 5 | 2.00100 / 29.13 | element 13 |
| 23 | 8.938 | 4 | air |  |
| 24 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.83 | mm | 0.0393 | printed | TABLE-US-00093 or the text next to it |
| m | magnification |  | -2.04 |  | 0.0082 | printed | TABLE-US-00093 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 1.54, 0.07 and 0.46 micrometers.
