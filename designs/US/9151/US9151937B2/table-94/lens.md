# Microscope objective for a close object, 11 elements, 6.84 mm, magnification 4.09, NA 0.69

- lens: US9151937B2/table-94
- source: US9151937B2
- example: TABLE-US-00094 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.84
- numerical_aperture: 0.69
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 6.84 mm, the magnification
-4.09 and the numerical aperture on the side of the object 0.69.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 0.9998 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.69.
- Field: object heights up to 0.5501.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.000 | 8.75 | 1.84666 / 23.78 | element 1 |
| 2 | -7.538 | 0.1 | air |  |
| 3 | -519.674 | 2.18 | 1.84666 / 23.78 | element 2 |
| 4 | -20.460 | 3.68 | air |  |
| 5 | 11.754 | 2.66 | 1.49700 / 81.61 | element 3 |
| 6 | 57.369 | 0.1 | air |  |
| 7 | 12.489 | 3.87 | 1.69680 / 55.53 | element 4 |
| 8 | -10.229 | 0.5 | 1.72151 / 29.23 | element 5 |
| 9 | 7.301 | 2.63 | air |  |
| 10 | infinity | 0.96 | air | stop |
| 11 | -31.688 | 0.5 | 1.84666 / 23.78 | element 6 |
| 12 | 8.281 | 3.25 | 1.59522 / 67.74 | element 7 |
| 13 | -17.511 | 0.1 | air |  |
| 14 | 13.000 | 2.53 | 1.49700 / 81.61 | element 8 |
| 15 | -175.541 | 18.98 | air |  |
| 16 | -115.321 | 0.5 | 1.49700 / 81.61 | element 9 |
| 17 | 15.268 | 3.47 | air |  |
| 18 | 29.518 | 2.47 | 1.84666 / 23.78 | element 10 |
| 19 | -38.911 | 10.28 | air |  |
| 20 | 9.569 | 7.36 | 2.00100 / 29.13 | element 11 |
| 21 | 5.000 | 4.46 | air |  |
| 22 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.84 | mm | 0.0274 | printed | TABLE-US-00094 or the text next to it |
| m | magnification |  | -4.09 |  | 0.016 | printed | TABLE-US-00094 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 2.47, 1.54 and 0.44 micrometers.
