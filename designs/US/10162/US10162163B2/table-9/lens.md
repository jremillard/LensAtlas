# Reproduction lens for a close object, 14 elements, 29.3 mm, magnification 0.4, NA 0.08

- lens: US10162163B2/table-9
- source: US10162163B2
- example: TABLE-US-00009 in text.md
- type: reproduction lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 29.3
- numerical_aperture: 0.08
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 14 elements and 10 aspheric
surfaces. The focal length is 29.3 mm, the magnification -0.4 and the numerical aperture on the side
of the object 0.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.8688 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.08.
- Field: object heights up to 24.975.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.667 | 12.54 | 1.74400 / 44.78 | element 1 |
| 2 | 110.182 | 0.7 | air |  |
| 3 | 56.524 | 7.98 | 1.85400 / 40.39 | element 2 |
| 4 | 340.596 | 19.31 | air |  |
| 5 | -15.539 | 1.5 | 1.58360 / 30.33 | element 3, asphere |
| 6 | 15.144 | 5.22 | air | asphere |
| 7 | 20.286 | 4.7 | 1.49700 / 81.61 | element 4 |
| 8 | -15.190 | 1.55 | air |  |
| 9 | -43.387 | 2.25 | 1.84666 / 23.78 | element 5 |
| 10 | -15.214 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 103.583 | 0.65 | air |  |
| 12 | infinity | -0.35 | air | stop |
| 13 | 18.240 | 3.36 | 1.53366 / 55.96 | element 7, asphere |
| 14 | -15.418 | 0.3 | air | asphere |
| 15 | -16.568 | 0.7 | 1.72047 / 34.71 | element 8 |
| 16 | 47.648 | 2.98 | 1.61800 / 63.33 | element 9 |
| 17 | -21.174 | 0.1 | air |  |
| 18 | 25.501 | 2.68 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 95.345 | 0.25 | air | asphere |
| 20 | 21.865 | 2.78 | 1.78590 / 44.20 | element 11 |
| 21 | 16.804 | 2.01 | air |  |
| 22 | 19.595 | 2.27 | 1.59551 / 39.24 | element 12 |
| 23 | 21.012 | 5.1 | air |  |
| 24 | -73.182 | 1.78 | 1.53366 / 55.96 | element 13, asphere |
| 25 | -15.000 | 1.15 | air | asphere |
| 26 | -14.873 | 2.5 | 1.53366 / 55.96 | element 14, asphere |
| 27 | 17.238 | 3 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 29 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 4.75413E-05 | -1.37198E-07 | 0 |
| 6 | -0.789 | 1.96241E-04 | 6.37208E-07 | 0 |
| 13 | 0 | -1.03779E-04 | -5.55608E-07 | 0 |
| 14 | -0.251 | 1.73339E-06 | 3.53019E-07 | 0 |
| 18 | 0 | -1.09187E-04 | 1.15659E-06 | 0 |
| 19 | 0 | -2.12928E-04 | 8.43884E-07 | 0 |
| 24 | 0 | -7.02693E-04 | 0 | 0 |
| 25 | 0 | 4.70862E-04 | 0 | 0 |
| 26 | 0 | 6.07403E-04 | -4.82564E-06 | 0 |
| 27 | 0 | -5.72039E-04 | 3.62103E-06 | -2.75557E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.3 | mm | 0.117 | printed | TABLE-US-00009 or the text next to it |
| m | magnification |  | -0.4 |  | 0.0041 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 80.4 | mm | 0.482 | printed | TABLE-US-00024 |
| f_element13 | focal length of element 13 in air |  | 35 | mm | 0.21 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | -14.6 | mm | 0.0876 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.83, 0.32 and 0.16
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 22 mm, object height 25.2
  mm, diameter of the stop 10.3 mm, greatest angle of a central ray at the image 25 degrees. This
  file gives 21.87, 24.98, 10.43 (filled by the rays at the printed numerical aperture) and 25.0.
- The image is sharp up to about 70 percent of the object height. At full height rays that fill 70
  percent of the stop land up to 0.2 mm apart. The other examples of the patent stay within 10
  micrometers there, so one printed number is probably wrong. No single digit, sign or power of ten
  in the table repairs it. The table stands as printed.
