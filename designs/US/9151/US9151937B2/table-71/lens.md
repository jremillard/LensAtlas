# Microscope objective for a close object, 15 elements, 3.86 mm, magnification 3.53, NA 0.6

- lens: US9151937B2/table-71
- source: US9151937B2
- example: TABLE-US-00071 in text.md
- type: microscope objective
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.86
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 15 elements. The focal length is 3.86 mm, the magnification
-3.53 and the numerical aperture on the side of the object 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.4214 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.6.
- Field: object heights up to 3.1275.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.708 | 5.42 | 1.85135 / 40.10 | element 1, asphere |
| 2 | 30.549 | 0.05 | air | asphere |
| 3 | 32.705 | 3.04 | 1.53366 / 55.96 | element 2, asphere |
| 4 | -33.718 | 0.05 | air | asphere |
| 5 | 30.277 | 5.37 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -9.108 | 1.92 | air | asphere |
| 7 | 30.171 | 4.74 | 1.63484 / 23.91 | element 4, asphere |
| 8 | -20.083 | 0.5 | air | asphere |
| 9 | -21.758 | 0.5 | 1.58360 / 30.33 | element 5, asphere |
| 10 | 20.217 | 0.31 | air | asphere |
| 11 | 22.752 | 5.35 | 1.49700 / 81.61 | element 6 |
| 12 | -11.085 | 0.5 | 1.72047 / 34.71 | element 7 |
| 13 | 109.760 | 1.33 | air |  |
| 14 | infinity | -1.02 | air | stop |
| 15 | 19.480 | 3.8 | 1.53366 / 55.96 | element 8, asphere |
| 16 | -36.243 | 0.5 | air | asphere |
| 17 | -46.615 | 2.73 | 1.49700 / 81.61 | element 9 |
| 18 | -13.271 | 1.29 | 1.72047 / 34.71 | element 10 |
| 19 | 63.152 | 10.17 | 1.49700 / 81.61 | element 11 |
| 20 | -21.328 | 5.57 | air |  |
| 21 | 33.223 | 2.86 | 1.84666 / 23.78 | element 12, asphere |
| 22 | 62.274 | 10.12 | air | asphere |
| 23 | 13.399 | 6.98 | 1.53366 / 55.96 | element 13, asphere |
| 24 | -44.297 | 0.1 | air | asphere |
| 25 | 23.820 | 4.79 | 1.53366 / 55.96 | element 14, asphere |
| 26 | 5.404 | 10.39 | air | asphere |
| 27 | -5.660 | 2.59 | 1.53366 / 55.96 | element 15, asphere |
| 28 | -57.346 | 1 | air | asphere |
| 29 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 30 | infinity | 1.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.324 | -5.99284E-04 | -2.07443E-05 | -5.78774E-08 |
| 2 | -8.453 | -3.06218E-04 | -6.2119E-07 | -3.79375E-09 |
| 3 | -10 | -2.32237E-05 | -4.72804E-07 | 1.21769E-08 |
| 4 | 9.824 | -9.50929E-05 | 4.2129E-07 | 1.39565E-08 |
| 5 | 0.977 | -1.41054E-06 | -7.40956E-07 | 9.05571E-09 |
| 6 | -1.674 | -1.61992E-06 | 3.89543E-07 | 9.27075E-09 |
| 7 | 4.822 | -3.06329E-06 | 5.40103E-07 | 3.7002E-10 |
| 8 | 0.187 | 1.04929E-04 | 2.3549E-07 | 2.61993E-09 |
| 9 | 1.884 | 1.43703E-05 | -1.78034E-07 | 9.8809E-09 |
| 10 | -9.975 | -1.06112E-04 | 2.10535E-07 | 3.08727E-09 |
| 15 | -0.105 | -1.01308E-05 | -9.94355E-08 | 2.46319E-09 |
| 16 | -9.295 | 5.21616E-05 | 2.67714E-07 | 8.32227E-10 |
| 21 | -0.825 | -4.71738E-06 | -1.19133E-07 | 6.33286E-10 |
| 22 | -9.836 | -2.62975E-05 | -4.49742E-08 | 5.50344E-10 |
| 23 | -1.187 | -5.59393E-05 | -2.19981E-07 | -1.27378E-09 |
| 24 | -9.425 | -3.4759E-06 | -2.14126E-07 | -4.68874E-10 |
| 25 | -10 | -9.66569E-05 | 9.71367E-07 | -4.26857E-09 |
| 26 | -1.038 | -1.80783E-04 | 9.34922E-07 | -2.73424E-09 |
| 27 | -0.796 | 2.33856E-05 | 1.1076E-06 | -4.51672E-08 |
| 28 | 0.564 | -3.12661E-04 | 2.54558E-07 | -1.58646E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00071 or the text next to it |
| m | magnification |  | -3.53 |  | 0.014 | printed | TABLE-US-00071 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -18.12 | mm | 0.109 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 31.61 | mm | 0.19 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 14.76 | mm | 0.0886 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 19.71 | mm | 0.118 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -17.88 | mm | 0.107 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | 15.83 | mm | 0.095 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -13.95 | mm | 0.0837 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 24.32 | mm | 0.146 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 36.34 | mm | 0.218 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -15.11 | mm | 0.0907 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 33.42 | mm | 0.201 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | 80.48 | mm | 0.483 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | 20.12 | mm | 0.121 | printed | TABLE-US-00101 |
| f_element14 | focal length of element 14 in air |  | -14.4 | mm | 0.0864 | printed | TABLE-US-00101 |
| f_element15 | focal length of element 15 in air |  | -11.98 | mm | 0.0719 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.7, 0.05 and 0.2
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 1.42 mm, object height 3.1
  mm, diameter of the stop 14.83 mm, greatest angle of a central ray at the image 22.04 degrees.
  This file gives 1.42, 3.13, 14.87 (filled by the rays at the printed numerical aperture) and 22.1.
