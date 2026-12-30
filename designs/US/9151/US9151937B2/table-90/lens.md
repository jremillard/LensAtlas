# Microscope objective for a close object, 13 elements, 10.15 mm, magnification 2.04, NA 0.39

- lens: US9151937B2/table-90
- source: US9151937B2
- example: TABLE-US-00090 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.15
- numerical_aperture: 0.39
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 10.15 mm, the magnification
-2.04 and the numerical aperture on the side of the object 0.39.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 3.9975 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.39.
- Field: object heights up to 1.3824.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.000 | 5 | 2.00100 / 29.13 | element 1 |
| 2 | 14.403 | 4.74 | 1.90366 / 31.32 | element 2 |
| 3 | -10.848 | 0.13 | air |  |
| 4 | 19.239 | 3.06 | 1.84666 / 23.78 | element 3 |
| 5 | -35.634 | 2.85 | air |  |
| 6 | 11.706 | 2.97 | 1.49700 / 81.61 | element 4 |
| 7 | -23.462 | 1.87 | 1.72916 / 54.68 | element 5 |
| 8 | -10.000 | 0.5 | 1.76182 / 26.52 | element 6 |
| 9 | 8.807 | 2.18 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 160.537 | 0.5 | 1.84666 / 23.78 | element 7 |
| 12 | 7.000 | 2.91 | 1.65160 / 58.55 | element 8 |
| 13 | -17.489 | 0.1 | air |  |
| 14 | 6.830 | 3.73 | 1.49700 / 81.61 | element 9 |
| 15 | -12.198 | 0.82 | air |  |
| 16 | -8.988 | 2.29 | 1.72825 / 28.46 | element 10 |
| 17 | 8.015 | 2.84 | air |  |
| 18 | 30.017 | 3 | 1.84666 / 23.78 | element 11 |
| 19 | -9.829 | 4.23 | air |  |
| 20 | -6.731 | 0.5 | 1.43875 / 94.93 | element 12 |
| 21 | 7.361 | 0.72 | air |  |
| 22 | 7.764 | 5 | 2.00100 / 29.13 | element 13 |
| 23 | 17.906 | 4.14 | air |  |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.15 | mm | 0.0406 | printed | TABLE-US-00090 or the text next to it |
| m | magnification |  | -2.04 |  | 0.0082 | printed | TABLE-US-00090 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.35 | mm | 0.0321 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 7.52 | mm | 0.0451 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 15.14 | mm | 0.0908 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 16.17 | mm | 0.097 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 22.58 | mm | 0.135 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -6.08 | mm | 0.0365 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -8.66 | mm | 0.052 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 8.05 | mm | 0.0483 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 9.42 | mm | 0.0565 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -5.5 | mm | 0.033 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 9.06 | mm | 0.0544 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -7.93 | mm | 0.0476 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | 10.98 | mm | 0.0659 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.44, 1.55 and 0.74
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 4 mm, object height 1.4
  mm, diameter of the stop 7 mm, greatest angle of a central ray at the image 5.62 degrees. This
  file gives 4.00, 1.38, 6.91 (filled by the rays at the printed numerical aperture) and 5.6.
