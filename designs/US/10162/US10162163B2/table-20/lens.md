# Reproduction lens for a close object, 14 elements, 17.14 mm, magnification 0.7, NA 0.2

- lens: US10162163B2/table-20
- source: US10162163B2
- example: TABLE-US-00020 in text.md
- type: reproduction lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.14
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 14 elements and 12 aspheric
surfaces. The focal length is 17.14 mm, the magnification -0.7 and the numerical aperture on the
side of the object 0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 17.3249 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.2.
- Field: object heights up to 7.0286.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -54.261 | 3.17 | 1.59522 / 67.74 | element 1 |
| 2 | -18.186 | 1 | air |  |
| 3 | 18.851 | 4.02 | 1.75520 / 27.51 | element 2 |
| 4 | -91.514 | 2.75 | air |  |
| 5 | -25.396 | 0.7 | 1.67270 / 32.10 | element 3 |
| 6 | 10.785 | 4.88 | air |  |
| 7 | 53.315 | 3.04 | 1.69100 / 54.82 | element 4, asphere |
| 8 | -54.764 | 0.1 | air |  |
| 9 | 22.477 | 4.41 | 1.49700 / 81.61 | element 5 |
| 10 | -16.111 | 0.1 | air | asphere |
| 11 | 10.609 | 2.67 | 1.65412 / 39.68 | element 6 |
| 12 | -439.195 | 0.7 | 1.72047 / 34.71 | element 7 |
| 13 | 7.839 | 1.47 | air |  |
| 14 | infinity | 1.02 | air | stop |
| 15 | -11.743 | 0.7 | 1.72047 / 34.71 | element 8 |
| 16 | 8.055 | 4.41 | 1.61800 / 63.33 | element 9 |
| 17 | -15.206 | 0.3 | air |  |
| 18 | -38.253 | 4.5 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -13.427 | 2.98 | air | asphere |
| 20 | -48.786 | 4.5 | 1.49700 / 81.61 | element 11, asphere |
| 21 | -11.803 | 1.24 | air | asphere |
| 22 | 27.742 | 4.5 | 1.75520 / 27.51 | element 12, asphere |
| 23 | -66.985 | 0.1 | air | asphere |
| 24 | 25.387 | 2.92 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 9.988 | 4.49 | air | asphere |
| 26 | -11.541 | 0.7 | 1.53368 / 55.90 | element 14, asphere |
| 27 | 31.354 | 0.93 | air | asphere |
| 28 | infinity | 0.4 | 1.51640 / 65.06 | filter or cover glass |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | -1.4354E-05 |
| 10 | -0.973 | -4.39795E-05 |
| 18 | -0.579 | -1.20369E-04 |
| 19 | 0 | 9.76785E-05 |
| 20 | 0 | -3.96436E-07 |
| 21 | 0 | 3.3203E-05 |
| 22 | -4 | 3.54179E-05 |
| 23 | 0 | 2.28057E-05 |
| 24 | 0 | 1.39991E-04 |
| 25 | 0 | 1.19101E-04 |
| 26 | 0 | 9.75033E-05 |
| 27 | 0 | -3.51511E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.14 | mm | 0.0686 | printed | TABLE-US-00020 or the text next to it |
| m | magnification |  | -0.7 |  | 0.0028 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 44.5 | mm | 0.267 | printed | TABLE-US-00024 |
| f_element13 | focal length of element 13 in air |  | -33 | mm | 0.198 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | -15.7 | mm | 0.0942 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 4.48, 0.55 and 0.23
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 17.3 mm, object height 7
  mm, diameter of the stop 8.1 mm, greatest angle of a central ray at the image 14.6 degrees. This
  file gives 17.32, 7.03, 8.14 (filled by the rays at the printed numerical aperture) and 14.7.
