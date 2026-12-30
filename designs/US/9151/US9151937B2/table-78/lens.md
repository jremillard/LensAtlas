# Microscope objective for a close object, 14 elements, 4.88 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-78
- source: US9151937B2
- example: TABLE-US-00078 in text.md
- type: microscope objective
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.88
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 14 elements. The focal length is 4.88 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.3914 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.5714.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.094 | 2.25 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -21.978 | 0.05 | air | asphere |
| 3 | 14.759 | 2.61 | 1.84666 / 23.77 | element 2, asphere |
| 4 | -12.484 | 1.35 | air | asphere |
| 5 | -12.647 | 0.5 | 1.58364 / 30.30 | element 3, asphere |
| 6 | -300.282 | 0.05 | air | asphere |
| 7 | 8.853 | 2.98 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -6.900 | 0.75 | air | asphere |
| 9 | -25.846 | 1.61 | 1.61800 / 63.33 | element 5 |
| 10 | -5.005 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 8.524 | 2.75 | air |  |
| 12 | infinity | 0.24 | air | stop |
| 13 | -16.089 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 10.367 | 1.58 | 1.61800 / 63.33 | element 8 |
| 15 | -11.398 | 0.05 | air |  |
| 16 | 14.113 | 1.91 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -13.179 | 0.05 | air | asphere |
| 18 | 12.193 | 2.41 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -16.975 | 0.56 | air | asphere |
| 20 | -11.963 | 0.46 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -1533.737 | 1.63 | air | asphere |
| 22 | 14.750 | 1.84 | 1.63490 / 23.88 | element 12, asphere |
| 23 | -19.850 | 4.58 | air | asphere |
| 24 | -8.763 | 0.5 | 1.53368 / 55.90 | element 13, asphere |
| 25 | -22.584 | 1.25 | air | asphere |
| 26 | -5.430 | 0.5 | 1.53368 / 55.90 | element 14, asphere |
| 27 | 17.171 | 1 | air | asphere |
| 28 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 29 | infinity | 1.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.753 | 1.53644E-04 | 3.51095E-05 | 3.76371E-07 | 0 |
| 2 | -52.983 | 1.19282E-03 | -4.36922E-05 | 4.49809E-07 | 0 |
| 3 | -1.023 | -4.33927E-05 | 1.26681E-06 | 1.6967E-08 | 0 |
| 4 | -2.862 | 8.9243E-06 | 4.4311E-06 | -2.90479E-08 | 0 |
| 5 | 0 | 1.82796E-04 | -3.80553E-06 | -3.13184E-07 | 0 |
| 6 | 0 | -1.74059E-04 | -1.12245E-06 | -3.34962E-07 | 0 |
| 7 | -2.012 | 1.52723E-05 | -8.41101E-06 | 3.66174E-07 | 0 |
| 8 | -3.986 | 8.69409E-06 | 1.21957E-06 | 2.32185E-07 | 0 |
| 16 | -1.895 | 1.31025E-04 | -4.14291E-07 | -1.11771E-07 | 0 |
| 17 | -0.03 | 5.11989E-06 | 1.41228E-06 | 0 | 0 |
| 18 | 0 | 3.58772E-05 | 3.6879E-06 | 0 | 0 |
| 19 | -0.665 | -9.13946E-05 | -9.02423E-06 | -1.32639E-07 | 0 |
| 20 | -0.869 | 9.86704E-05 | -1.9722E-05 | 3.10896E-08 | 0 |
| 21 | 0 | 1.0934E-04 | 1.74012E-06 | 0 | 0 |
| 22 | -7.881 | 4.76596E-05 | 1.36921E-06 | -6.41081E-08 | -1.9883E-09 |
| 23 | 0 | -1.16502E-04 | -1.10099E-07 | -1.34141E-08 | -1.2332E-09 |
| 24 | -0.003 | -2.69363E-03 | 5.72972E-05 | -2.11668E-06 | -1.7959E-08 |
| 25 | 0 | -1.49191E-04 | -1.19921E-05 | -8.57893E-07 | 0 |
| 26 | 0 | -2.57594E-04 | 1.16204E-05 | -9.02596E-07 | 0 |
| 27 | -68.041 | -2.6593E-03 | 7.91869E-05 | -3.96242E-06 | 4.79066E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | TABLE-US-00078 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00078 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -13.03 | mm | 0.0782 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 8.36 | mm | 0.0502 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | -22.64 | mm | 0.136 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 8.32 | mm | 0.0499 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 9.76 | mm | 0.0586 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -4.28 | mm | 0.0257 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -8.65 | mm | 0.0519 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 9.03 | mm | 0.0542 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 14.04 | mm | 0.0842 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 14.68 | mm | 0.0881 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -20.66 | mm | 0.124 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | 13.61 | mm | 0.0817 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -27.17 | mm | 0.163 | printed | TABLE-US-00101 |
| f_element14 | focal length of element 14 in air |  | -7.67 | mm | 0.046 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.78, 0.93 and 0.57
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 2.4 mm, object height 3.6
  mm, diameter of the stop 4.66 mm, greatest angle of a central ray at the image 25.13 degrees. This
  file gives 2.39, 3.57, 4.66 (filled by the rays at the printed numerical aperture) and 25.1.
