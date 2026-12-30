# Microscope objective for a close object, 12 elements, 5.76 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-20
- source: US9151937B2
- example: TABLE-US-00020 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.76
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 5.76 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 13.8039 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.834 | 2.51 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -14.478 | 0.74 | air | asphere |
| 3 | -13.008 | 0.7 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 10.024 | 0.11 | air | asphere |
| 5 | 6.167 | 4.69 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -9.896 | 0.16 | air | asphere |
| 7 | 14.247 | 2.75 | 1.61800 / 63.33 | element 4 |
| 8 | -9.168 | 0.89 | 1.72047 / 34.71 | element 5 |
| 9 | 8.096 | 1.17 | air |  |
| 10 | infinity | 1.16 | air | stop |
| 11 | -9.133 | 0.89 | 1.72047 / 34.71 | element 6 |
| 12 | 13.575 | 1.99 | 1.61800 / 63.33 | element 7 |
| 13 | -13.167 | 0.1 | air |  |
| 14 | 35.940 | 1.45 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -35.021 | 0.1 | air | asphere |
| 16 | 9.242 | 1.85 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 17.291 | 2.09 | air | asphere |
| 18 | 14.145 | 2 | 1.63490 / 23.88 | element 10, asphere |
| 19 | -39.253 | 5.67 | air | asphere |
| 20 | -5.955 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 21 | -14.900 | 2.22 | air | asphere |
| 22 | -5.519 | 0.9 | 1.53368 / 55.90 | element 12, asphere |
| 23 | -70.863 | 1.2 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.50492E-04 | -3.5478E-06 |
| 2 | -2.669 | 2.22005E-04 | -2.69213E-06 |
| 3 | 0 | 3.10091E-04 | 0 |
| 4 | 0 | -3.25978E-04 | 0 |
| 5 | -1.313 | -2.31327E-04 | 3.63551E-06 |
| 6 | -1.763 | 1.38063E-04 | -2.69269E-07 |
| 14 | -0.579 | 1.44838E-04 | -1.01594E-06 |
| 15 | 0 | 2.79291E-04 | -6.6064E-07 |
| 16 | 0 | 1.42801E-04 | 2.79003E-07 |
| 17 | 0 | -1.94371E-04 | 1.98964E-06 |
| 18 | -2.995 | 2.02338E-04 | -3.03901E-06 |
| 19 | 0 | 3.16281E-04 | -2.16676E-06 |
| 20 | 0 | 1.23235E-03 | 0 |
| 21 | 0 | 7.37586E-04 | 0 |
| 22 | 0 | 1.78231E-04 | 0 |
| 23 | -207.247 | -9.71403E-04 | -5.03108E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.76 | mm | 0.023 | printed | TABLE-US-00020 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.16 | mm | 0.073 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -9.59 | mm | 0.0575 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 8.46 | mm | 0.0508 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 9.45 | mm | 0.0567 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -5.84 | mm | 0.035 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -7.46 | mm | 0.0448 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 11.13 | mm | 0.0668 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 35.93 | mm | 0.216 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 37.12 | mm | 0.223 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 16.62 | mm | 0.0997 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -19.11 | mm | 0.115 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -11.27 | mm | 0.0676 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.7, 0.13 and 0.19
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 13.8 mm, object height 3.7
  mm, diameter of the stop 5.58 mm, greatest angle of a central ray at the image 24.38 degrees. This
  file gives 13.80, 3.70, 5.60 (filled by the rays at the printed numerical aperture) and 24.4.
