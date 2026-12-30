# Microscope objective for a close object, 13 elements, 9.96 mm, magnification 2.04, NA 0.41

- lens: US9151937B2/table-91
- source: US9151937B2
- example: TABLE-US-00091 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.96
- numerical_aperture: 0.41
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 9.96 mm, the magnification
-2.04 and the numerical aperture on the side of the object 0.41.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 3.9899 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.41.
- Field: object heights up to 1.1029.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.000 | 4.63 | 2.00100 / 29.13 | element 1 |
| 2 | 18.300 | 3.42 | 1.90366 / 31.32 | element 2 |
| 3 | -9.713 | 0.1 | air |  |
| 4 | 14.345 | 2.73 | 1.84666 / 23.78 | element 3 |
| 5 | -82.083 | 3.46 | air |  |
| 6 | 12.268 | 2.91 | 1.49700 / 81.61 | element 4 |
| 7 | -11.850 | 1.47 | 1.72916 / 54.68 | element 5 |
| 8 | -10.000 | 0.5 | 1.76182 / 26.52 | element 6 |
| 9 | 9.606 | 2.02 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 59.973 | 0.5 | 1.84666 / 23.78 | element 7 |
| 12 | 7.193 | 2.8 | 1.65160 / 58.55 | element 8 |
| 13 | -15.686 | 0.1 | air |  |
| 14 | 7.063 | 3.37 | 1.49700 / 81.61 | element 9 |
| 15 | -11.667 | 0.75 | air |  |
| 16 | -9.306 | 5 | 1.63980 / 34.46 | element 10 |
| 17 | 6.435 | 4.14 | air |  |
| 18 | 19.482 | 2.64 | 2.00100 / 29.13 | element 11 |
| 19 | -12.687 | 1.49 | air |  |
| 20 | -10.019 | 0.5 | 1.43875 / 94.93 | element 12 |
| 21 | 6.821 | 0.73 | air |  |
| 22 | 7.316 | 5 | 2.00100 / 29.13 | element 13 |
| 23 | 8.425 | 4 | air |  |
| 24 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.96 | mm | 0.0398 | printed | TABLE-US-00091 or the text next to it |
| m | magnification |  | -2.04 |  | 0.0082 | printed | TABLE-US-00091 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 4.63, 1.71 and 0.84 micrometers.
