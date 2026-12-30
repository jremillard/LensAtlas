# Reproduction lens for a close object, 11 elements, 13.26 mm, magnification 0.8, NA 0.15

- lens: US10162163B2/table-21
- source: US10162163B2
- example: TABLE-US-00021 in text.md
- type: reproduction lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.26
- numerical_aperture: 0.15
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 11 elements and 5 aspheric
surfaces. The focal length is 13.26 mm, the magnification -0.8 and the numerical aperture on the
side of the object 0.15.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 17.4472 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.15.
- Field: object heights up to 6.15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.335 | 1 | 1.72503 / 46.41 | element 1 |
| 2 | 14.070 | 3.48 | 1.67117 / 39.75 | element 2 |
| 3 | 99.957 | 2.44 | air |  |
| 4 | 40.804 | 3.54 | 1.49700 / 81.61 | element 3 |
| 5 | -18.956 | 9.61 | air | asphere |
| 6 | 11.976 | 3.07 | 1.61800 / 63.33 | element 4 |
| 7 | -12.669 | 0.7 | 1.71736 / 29.52 | element 5 |
| 8 | 15.989 | 0.77 | air |  |
| 9 | infinity | 3.12 | air | stop |
| 10 | -13.213 | 2 | 1.61743 / 36.63 | element 6 |
| 11 | 20.439 | 3.5 | 1.65472 / 41.91 | element 7 |
| 12 | -20.352 | 0.91 | air |  |
| 13 | 15.684 | 4.5 | 1.49700 / 81.61 | element 8, asphere |
| 14 | -19.173 | 0.5 | air | asphere |
| 15 | 18.461 | 4.48 | 1.86400 / 40.58 | element 9 |
| 16 | -35.815 | 0.86 | air |  |
| 17 | -47.078 | 0.72 | 1.55923 / 64.00 | element 10 |
| 18 | 16.643 | 2.37 | air |  |
| 19 | -8.191 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 20 | 14.018 | 3 | air | asphere |
| 21 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | 6.00125E-05 | 0 |
| 13 | -0.579 | -5.74141E-05 | 0 |
| 14 | 0 | 7.19502E-05 | 0 |
| 19 | 0 | 5.80084E-04 | 0 |
| 20 | 0 | 1.02743E-05 | -9.27668E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.26 | mm | 0.053 | printed | TABLE-US-00021 or the text next to it |
| m | magnification |  | -0.8 |  | 0.0032 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -37.2 | mm | 0.223 | printed | TABLE-US-00024 |
| f_element10 | focal length of element 10 in air |  | -21.9 | mm | 0.131 | printed | TABLE-US-00024 |
| f_element11 | focal length of element 11 in air |  | -9.6 | mm | 0.06 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 4.12, 0.73 and 0.06
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 17.4 mm, object height 6.1
  mm, diameter of the stop 5.8 mm, greatest angle of a central ray at the image 21.1 degrees. This
  file gives 17.45, 6.15, 5.77 (filled by the rays at the printed numerical aperture) and 21.2.
