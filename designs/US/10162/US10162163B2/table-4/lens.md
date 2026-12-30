# Reproduction lens for a close object, 14 elements, 44.93 mm, magnification 0.35, NA 0.07

- lens: US10162163B2/table-4
- source: US10162163B2
- example: TABLE-US-00004 in text.md
- type: reproduction lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.93
- numerical_aperture: 0.07
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 14 elements and 10 aspheric
surfaces. The focal length is 44.93 mm, the magnification -0.35 and the numerical aperture on the
side of the object 0.07.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 59.9171 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.07.
- Field: object heights up to 51.0857.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5221.748 | 16.37 | 1.73077 / 40.51 | element 1 |
| 2 | -175.401 | 1.76 | air |  |
| 3 | -233855.651 | 13.32 | 1.62041 / 60.29 | element 2 |
| 4 | -154.905 | 60.7 | air |  |
| 5 | -28.919 | 1.71 | 1.58360 / 30.33 | element 3, asphere |
| 6 | 107.810 | 7.7 | air | asphere |
| 7 | 59.011 | 5.45 | 1.49700 / 81.61 | element 4 |
| 8 | -46.139 | 0.49 | air |  |
| 9 | -5647.022 | 4.32 | 1.84666 / 23.78 | element 5 |
| 10 | -34.878 | 1.5 | 1.72047 / 34.71 | element 6 |
| 11 | 57.168 | 2.71 | air |  |
| 12 | infinity | 0.37 | air | stop |
| 13 | 35.185 | 6.57 | 1.53366 / 55.96 | element 7, asphere |
| 14 | -27.032 | 0.1 | air | asphere |
| 15 | -34.971 | 1.53 | 1.72047 / 34.71 | element 8 |
| 16 | 39.286 | 5.51 | 1.61800 / 63.33 | element 9 |
| 17 | -98.149 | 0.1 | air |  |
| 18 | 73.902 | 5.84 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -59.493 | 0.61 | air | asphere |
| 20 | 26.168 | 5.7 | 1.72000 / 43.69 | element 11 |
| 21 | 79.838 | 1.2 | air |  |
| 22 | 90.083 | 1.67 | 1.58313 / 59.38 | element 12 |
| 23 | 17.384 | 11.71 | air |  |
| 24 | -473.682 | 3.37 | 1.53366 / 55.96 | element 13, asphere |
| 25 | -62.504 | 11.18 | air | asphere |
| 26 | -25.843 | 5 | 1.53366 / 55.96 | element 14, asphere |
| 27 | 99.885 | 2.51 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 29 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 1.28943E-05 | -1.34791E-08 | 0 |
| 6 | 0 | 2.19446E-05 | 4.90652E-09 | 0 |
| 13 | 0 | -1.04019E-05 | 4.75397E-09 | 0 |
| 14 | -0.578 | 4.09529E-06 | -3.74743E-09 | 0 |
| 18 | -5.841 | 3.85564E-06 | 1.35308E-09 | 0 |
| 19 | 0 | -5.49975E-06 | 9.32029E-09 | 0 |
| 24 | 0 | -6.28772E-06 | 0 | 0 |
| 25 | 0 | 7.74267E-06 | 0 | 0 |
| 26 | 0.304 | 1.88714E-05 | 8.00602E-09 | 0 |
| 27 | 0 | -2.1958E-05 | 9.18849E-09 | -5.39544E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.93 | mm | 0.18 | printed | TABLE-US-00004 or the text next to it |
| m | magnification |  | -0.35 |  | 0.0046 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 232.5 | mm | 1.4 | printed | TABLE-US-00024 |
| f_element13 | focal length of element 13 in air |  | 134.5 | mm | 0.807 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | -37.9 | mm | 0.227 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.55, 0.42 and 0.3
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 60 mm, object height 50.5
  mm, diameter of the stop 19.9 mm, greatest angle of a central ray at the image 23.4 degrees. This
  file gives 59.92, 51.09, 19.66 (filled by the rays at the printed numerical aperture) and 22.4.
