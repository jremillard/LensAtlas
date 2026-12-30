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
| f_element1 | focal length of element 1 in air |  | -5.97 | mm | 0.0358 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 7.45 | mm | 0.0447 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 14.61 | mm | 0.0877 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 12.63 | mm | 0.0758 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 65.83 | mm | 0.395 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -6.36 | mm | 0.0382 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -9.7 | mm | 0.0582 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 7.95 | mm | 0.0477 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 9.41 | mm | 0.0565 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -5.29 | mm | 0.0317 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 8 | mm | 0.048 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -9.17 | mm | 0.055 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | 17.06 | mm | 0.102 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 4.63, 1.71 and 0.84
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 4 mm, object height 1.1
  mm, diameter of the stop 7.05 mm, greatest angle of a central ray at the image 5.61 degrees. This
  file gives 3.99, 1.10, 6.92 (filled by the rays at the printed numerical aperture) and 5.6.
