# Reproduction lens for a close object, 14 elements, 43.17 mm, magnification 0.43, NA 0.09

- lens: US10162163B2/table-3
- source: US10162163B2
- example: TABLE-US-00003 in text.md
- type: reproduction lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 43.17
- numerical_aperture: 0.09
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 14 elements and 10 aspheric
surfaces. The focal length is 43.17 mm, the magnification -0.43 and the numerical aperture on the
side of the object 0.09.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60.0237 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.09.
- Field: object heights up to 50.2093.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 785.203 | 17.18 | 1.73077 / 40.51 | element 1 |
| 2 | -184.196 | 1.93 | air |  |
| 3 | -2678.237 | 12.98 | 1.62041 / 60.29 | element 2 |
| 4 | -145.494 | 50.67 | air |  |
| 5 | -30.827 | 1.51 | 1.58360 / 30.33 | element 3, asphere |
| 6 | 95.512 | 7.59 | air | asphere |
| 7 | 53.150 | 7.49 | 1.49700 / 81.61 | element 4 |
| 8 | -52.675 | 8.62 | air |  |
| 9 | 146.229 | 4.61 | 1.84666 / 23.78 | element 5 |
| 10 | -47.030 | 1.5 | 1.72047 / 34.71 | element 6 |
| 11 | 38.883 | 2.25 | air |  |
| 12 | infinity | -1.67 | air | stop |
| 13 | 27.718 | 6.8 | 1.53366 / 55.96 | element 7, asphere |
| 14 | -32.871 | 0.1 | air | asphere |
| 15 | -44.072 | 1.5 | 1.72047 / 34.71 | element 8 |
| 16 | 33.967 | 5.2 | 1.61800 / 63.33 | element 9 |
| 17 | -362.839 | 0.1 | air |  |
| 18 | 51.346 | 5.9 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -80.998 | 0.9 | air | asphere |
| 20 | 26.330 | 5.8 | 1.72000 / 43.69 | element 11 |
| 21 | 77.752 | 1.22 | air |  |
| 22 | 96.582 | 1.67 | 1.58313 / 59.38 | element 12 |
| 23 | 17.842 | 12.03 | air |  |
| 24 | -100.399 | 3.8 | 1.53366 / 55.96 | element 13, asphere |
| 25 | -46.976 | 11.29 | air | asphere |
| 26 | -20.198 | 5 | 1.53366 / 55.96 | element 14, asphere |
| 27 | 2674.981 | 3.04 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 29 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 9.85445E-06 | -7.07014E-09 | 0 |
| 6 | 0.991 | 1.57913E-05 | 1.95861E-09 | 0 |
| 13 | 0 | -1.05103E-05 | 3.4544E-09 | 0 |
| 14 | -0.274 | 2.79279E-06 | 1.46711E-09 | 0 |
| 18 | -0.233 | 5.27095E-06 | 9.84958E-10 | 0 |
| 19 | -23.478 | -4.18438E-06 | 1.12794E-08 | 0 |
| 24 | 38.739 | -1.06404E-05 | 0 | 0 |
| 25 | 0 | -5.02093E-06 | 0 | 0 |
| 26 | -0.052 | 2.79272E-05 | 4.91374E-09 | 0 |
| 27 | 0 | -2.08432E-05 | 2.73821E-08 | -8.44032E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43.17 | mm | 0.173 | printed | TABLE-US-00003 or the text next to it |
| m | magnification |  | -0.43 |  | 0.0026 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 205.7 | mm | 1.23 | printed | TABLE-US-00024 |
| f_element13 | focal length of element 13 in air |  | 161.4 | mm | 0.968 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | -37.5 | mm | 0.225 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.45, 0.65 and 0.15
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 60 mm, object height 50.5
  mm, diameter of the stop 22.5 mm, greatest angle of a central ray at the image 24 degrees. This
  file gives 60.02, 50.21, 23.65 (filled by the rays at the printed numerical aperture) and 23.3.
