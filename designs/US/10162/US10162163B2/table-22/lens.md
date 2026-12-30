# Reproduction lens for a close object, 10 elements, 13.1 mm, magnification 0.81, NA 0.18

- lens: US10162163B2/table-22
- source: US10162163B2
- example: TABLE-US-00022 in text.md
- type: reproduction lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.1
- numerical_aperture: 0.18
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 10 elements and 6 aspheric
surfaces. The focal length is 13.1 mm, the magnification -0.81 and the numerical aperture on the
side of the object 0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 17.9411 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.18.
- Field: object heights up to 6.0741.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.075 | 4.41 | 1.80860 / 40.42 | element 1 |
| 2 | -41.203 | 0.74 | air |  |
| 3 | 93.850 | 2.85 | 1.49700 / 81.61 | element 2 |
| 4 | -27.831 | 5.97 | air | asphere |
| 5 | 11.037 | 3.94 | 1.61800 / 63.33 | element 3 |
| 6 | -17.959 | 1.01 | 1.71736 / 29.52 | element 4 |
| 7 | 9.255 | 1.71 | air |  |
| 8 | infinity | 1.13 | air | stop |
| 9 | -7.786 | 1.5 | 1.62588 / 35.70 | element 5 |
| 10 | 14.384 | 3.5 | 1.67790 / 55.34 | element 6 |
| 11 | -14.292 | 0.1 | air |  |
| 12 | 11.464 | 4.37 | 1.49700 / 81.61 | element 7, asphere |
| 13 | -15.725 | 2.08 | air | asphere |
| 14 | 20.070 | 4.27 | 1.76182 / 26.52 | element 8 |
| 15 | -66.782 | 0.88 | air |  |
| 16 | -32.952 | 1.53 | 1.53368 / 55.90 | element 9 |
| 17 | -30.112 | 1.68 | air | asphere |
| 18 | -7.257 | 0.7 | 1.53368 / 55.90 | element 10, asphere |
| 19 | 15.178 | 3 | air | asphere |
| 20 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 4.08312E-05 | -1.88966E-08 |
| 12 | -0.579 | -2.47611E-05 | 2.78355E-07 |
| 13 | 0 | 1.52112E-04 | -1.20062E-07 |
| 17 | 0 | -1.03934E-04 | 2.50226E-06 |
| 18 | 0 | 3.08242E-04 | 7.28592E-06 |
| 19 | 0 | -2.23467E-04 | 2.738E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.1 | mm | 0.0524 | printed | TABLE-US-00022 or the text next to it |
| m | magnification |  | -0.81 |  | 0.0047 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 29.1 | mm | 0.175 | printed | TABLE-US-00024 |
| f_element9 | focal length of element 9 in air |  | 551.4 | mm | 3.31 | printed | TABLE-US-00024 |
| f_element10 | focal length of element 10 in air |  | -9.1 | mm | 0.06 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 4.04, 0.1 and 0.08
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 17.9 mm, object height 6.1
  mm, diameter of the stop 5.8 mm, greatest angle of a central ray at the image 20.7 degrees. This
  file gives 17.94, 6.07, 5.83 (filled by the rays at the printed numerical aperture) and 20.7.
