# Microscope objective for a close object, 10 elements, 10.22 mm, magnification 1.03, NA 0.15

- lens: US9151937B2/table-11
- source: US9151937B2
- example: TABLE-US-00011 in text.md
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.22
- numerical_aperture: 0.15
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 10 elements. The focal length is 10.22 mm, the magnification
-1.03 and the numerical aperture on the side of the object 0.15.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 25.0102 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.15.
- Field: object heights up to 4.7767.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.000 | 3.56 | 1.49700 / 81.61 | element 1 |
| 2 | -34.400 | 0.1 | air |  |
| 3 | 11.283 | 3.07 | 1.49700 / 81.61 | element 2 |
| 4 | 114.633 | 1.1 | air | asphere |
| 5 | 11.882 | 3.29 | 1.61800 / 63.33 | element 3 |
| 6 | -23.894 | 1.08 | 1.72047 / 34.71 | element 4 |
| 7 | 6.254 | 0.98 | air |  |
| 8 | infinity | 0.41 | air | stop |
| 9 | 28.157 | 0.7 | 1.90366 / 31.32 | element 5 |
| 10 | 12.525 | 1.62 | 1.61800 / 63.33 | element 6 |
| 11 | 29.622 | 4.65 | air |  |
| 12 | 19.060 | 2.87 | 1.49700 / 81.61 | element 7, asphere |
| 13 | -20.715 | 0.1 | air | asphere |
| 14 | 30.351 | 3.69 | 1.86400 / 40.58 | element 8 |
| 15 | -8.760 | 0.84 | 1.56384 / 60.67 | element 9 |
| 16 | 33.363 | 1.93 | air |  |
| 17 | -8.111 | 0.7 | 1.53368 / 55.90 | element 10, asphere |
| 18 | 20.135 | 3.7 | air | asphere |
| 19 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 20 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 1.82154E-04 | 0 |
| 12 | -0.579 | -2.53743E-05 | 0 |
| 13 | 0 | 1.30619E-04 | 0 |
| 17 | 0 | 2.60653E-04 | 0 |
| 18 | 0 | -2.39609E-04 | 9.46048E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.22 | mm | 0.0409 | printed | TABLE-US-00011 or the text next to it |
| m | magnification |  | -1.03 |  | 0.0044 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 21.53 | mm | 0.129 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 24.93 | mm | 0.15 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 13.31 | mm | 0.0799 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | -6.78 | mm | 0.0407 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -25.51 | mm | 0.153 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | 33.89 | mm | 0.203 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 20.46 | mm | 0.123 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 8.23 | mm | 0.0494 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | -12.22 | mm | 0.0733 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -10.74 | mm | 0.0644 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 2.36, 2.1 and 0.57
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 25 mm, object height 4.8
  mm, diameter of the stop 4.77 mm, greatest angle of a central ray at the image 20.41 degrees. This
  file gives 25.01, 4.78, 4.46 (filled by the rays at the printed numerical aperture) and 20.6.
