# Reproduction lens for a close object, 12 elements, 11.77 mm, magnification 0.7, NA 0.18

- lens: US10162163B2/table-17
- source: US10162163B2
- example: TABLE-US-00017 in text.md
- type: reproduction lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.77
- numerical_aperture: 0.18
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 12 elements and 10 aspheric
surfaces. The focal length is 11.77 mm, the magnification -0.7 and the numerical aperture on the
side of the object 0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.873 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.18.
- Field: object heights up to 7.0286.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.496 | 5 | 1.75520 / 27.51 | element 1 |
| 2 | -48.147 | 0.11 | air |  |
| 3 | -411.922 | 2.98 | 1.75520 / 27.51 | element 2 |
| 4 | -53.420 | 9.2 | air |  |
| 5 | -15.584 | 6.21 | 1.63980 / 34.46 | element 3 |
| 6 | 88.788 | 0.29 | air |  |
| 7 | 17.754 | 3.67 | 1.49700 / 81.61 | element 4 |
| 8 | -20.595 | 0.57 | air | asphere |
| 9 | 15.281 | 2.4 | 1.71700 / 47.92 | element 5 |
| 10 | -922.547 | 0.7 | 1.69895 / 30.13 | element 6 |
| 11 | 41.748 | 0.77 | air |  |
| 12 | infinity | 0.68 | air | stop |
| 13 | -49.176 | 0.7 | 1.68893 / 31.07 | element 7 |
| 14 | 10.388 | 0.12 | air | asphere |
| 15 | 10.130 | 3.32 | 1.49700 / 81.54 | element 8, asphere |
| 16 | -23.138 | 0.1 | air | asphere |
| 17 | infinity | 14.46 | 1.84666 / 23.78 | element 9 |
| 18 | infinity | 0.11 | air |  |
| 19 | 14.073 | 3.02 | 1.76182 / 26.52 | element 10, asphere |
| 20 | -25.604 | 0.82 | air | asphere |
| 21 | -301.832 | 0.76 | 1.53368 / 55.90 | element 11, asphere |
| 22 | 10.732 | 4 | air | asphere |
| 23 | -6.048 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 24 | 280.562 | 1 | air | asphere |
| 25 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -2.427 | 6.55778E-06 | 0 | 0 |
| 14 | 0 | 7.74428E-05 | 0 | 0 |
| 15 | -0.579 | 1.1421E-04 | 0 | 0 |
| 16 | 0 | 8.06412E-05 | 0 | 0 |
| 19 | 0 | -2.70276E-06 | -2.05877E-06 | 0 |
| 20 | 0 | 2.62769E-06 | 3.82714E-07 | 0 |
| 21 | 0 | -2.3765E-07 | 7.47463E-06 | 1.06625E-07 |
| 22 | 0 | 2.84086E-07 | -6.58956E-06 | 2.26599E-07 |
| 23 | 0 | -1.11575E-03 | 4.22639E-05 | 6.32025E-07 |
| 24 | 0 | -1.75257E-03 | 4.53363E-05 | 4.97358E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.77 | mm | 0.0471 | printed | TABLE-US-00017 or the text next to it |
| m | magnification |  | -0.7 |  | 0.0028 | printed | TABLE-US-00017 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 38.6 | mm | 0.232 | printed | TABLE-US-00024 |
| f_element11 | focal length of element 11 in air |  | -19.4 | mm | 0.116 | printed | TABLE-US-00024 |
| f_element12 | focal length of element 12 in air |  | -11.1 | mm | 0.0666 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 2.38, 1.06 and 0.21
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 21.9 mm, object height 7
  mm, diameter of the stop 10.3 mm, greatest angle of a central ray at the image 23 degrees. This
  file gives 21.87, 7.03, 10.25 (filled by the rays at the printed numerical aperture) and 23.1.
