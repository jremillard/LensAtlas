# Microscope objective for a close object, 13 elements, 6.16 mm, magnification 3.56, NA 0.6

- lens: US9151937B2/table-65
- source: US9151937B2
- example: TABLE-US-00065 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.16
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 6.16 mm, the magnification
-3.56 and the numerical aperture on the side of the object 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.1252 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.6.
- Field: object heights up to 1.5449.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.269 | 4.8 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -27.398 | 0.05 | air | asphere |
| 3 | 17.424 | 4.12 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -10.162 | 0.05 | air | asphere |
| 5 | 329.227 | 0.61 | 1.58364 / 30.30 | element 3, asphere |
| 6 | 23.639 | 0.05 | air | asphere |
| 7 | 7.301 | 4.38 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -16.656 | 0.05 | air | asphere |
| 9 | 26.802 | 3.49 | 1.61800 / 63.33 | element 5 |
| 10 | -7.076 | 0.5 | 1.72047 / 34.71 | element 6 |
| 11 | 11.663 | 1.25 | air |  |
| 12 | infinity | 0.71 | air | stop |
| 13 | -16.523 | 0.5 | 1.72047 / 34.71 | element 7 |
| 14 | 14.445 | 2.57 | 1.61800 / 63.33 | element 8 |
| 15 | -18.236 | 0.06 | air |  |
| 16 | 10.173 | 4.62 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -14.804 | 6.97 | air | asphere |
| 18 | -7.554 | 4.14 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -9.958 | 2.28 | air | asphere |
| 20 | -7.176 | 4.95 | 1.61421 / 25.60 | element 11, asphere |
| 21 | -5.830 | 2.02 | air | asphere |
| 22 | -11.735 | 2.84 | 1.63490 / 23.88 | element 12, asphere |
| 23 | -20.945 | 0.05 | air | asphere |
| 24 | 5.546 | 4.33 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 2.897 | 4.5 | air | asphere |
| 26 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 3.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.659 | -2.04816E-03 | 2.3532E-04 | -4.8152E-05 | 0 |
| 2 | -1.065 | -1.68684E-03 | 2.29728E-05 | -9.2518E-07 | 0 |
| 3 | -0.588 | 6.51788E-05 | 1.13163E-06 | 1.95724E-08 | 0 |
| 4 | -2.72 | 6.41977E-05 | 7.66373E-06 | -3.8682E-08 | 0 |
| 5 | -1871.246 | -1.46877E-05 | -2.79488E-07 | 0 | 0 |
| 6 | -0.064 | 2.14004E-05 | 4.39293E-08 | 0 | 0 |
| 7 | -2.423 | -9.35989E-05 | -1.7393E-06 | 5.12031E-08 | 0 |
| 8 | 1.436 | -7.63094E-05 | 4.05361E-07 | 1.19948E-08 | 0 |
| 16 | -1.67 | -3.89307E-05 | 5.41575E-07 | -3.89066E-09 | 0 |
| 17 | 0.072 | -6.09183E-05 | -2.19847E-07 | 6.07739E-09 | 0 |
| 18 | 0.089 | 9.88125E-06 | 2.25429E-06 | 5.40413E-08 | 0 |
| 19 | -2.92 | 2.34541E-05 | -1.7073E-06 | 1.38533E-08 | 0 |
| 20 | -0.618 | -1.37263E-05 | -1.25116E-06 | -8.15675E-08 | 0 |
| 21 | -1.185 | 1.29062E-04 | -1.87858E-06 | -1.27341E-08 | 0 |
| 22 | -30.535 | 2.12596E-04 | -2.32471E-06 | -3.18933E-08 | 2.4926E-11 |
| 23 | 0.06 | -1.3402E-04 | -1.7646E-07 | 8.5127E-10 | -1.31091E-10 |
| 24 | -4.296 | -8.13846E-04 | 6.17276E-06 | 7.50056E-08 | -7.0135E-10 |
| 25 | -1.86 | -8.20694E-04 | 2.77718E-05 | -5.24812E-07 | 5.58526E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.16 | mm | 0.0246 | printed | TABLE-US-00065 or the text next to it |
| m | magnification |  | -3.56 |  | 0.014 | printed | TABLE-US-00065 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.54 | mm | 0.0992 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 10.73 | mm | 0.0644 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | -43.67 | mm | 0.262 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 10.87 | mm | 0.0652 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 9.43 | mm | 0.0566 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -6.05 | mm | 0.0363 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -10.63 | mm | 0.0638 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 13.45 | mm | 0.0807 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 12.93 | mm | 0.0776 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -146.69 | mm | 0.88 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 21.08 | mm | 0.126 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -47.76 | mm | 0.287 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -26.31 | mm | 0.158 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.27, 0.42 and 0.41
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 1.13 mm, object height 1.5
  mm, diameter of the stop 8.68 mm, greatest angle of a central ray at the image 13.05 degrees. This
  file gives 1.13, 1.54, 8.62 (filled by the rays at the printed numerical aperture) and 13.0.
