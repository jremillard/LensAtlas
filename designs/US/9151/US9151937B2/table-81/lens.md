# Microscope objective for a close object, 13 elements, 4.27 mm, magnification 2, NA 0.32

- lens: US9151937B2/table-81
- source: US9151937B2
- example: TABLE-US-00081 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.27
- numerical_aperture: 0.32
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 4.27 mm, the magnification -2
and the numerical aperture on the side of the object 0.32.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.5018 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.32.
- Field: object heights up to 1.935.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.999 | 2.5 | 1.53368 / 55.90 | element 1 |
| 2 | -7.791 | 0.1 | air | asphere |
| 3 | 26.421 | 2.58 | 1.84666 / 23.77 | element 2, asphere |
| 4 | -8.717 | 0.45 | air |  |
| 5 | -16.546 | 0.5 | 1.58364 / 30.30 | element 3 |
| 6 | 7.490 | 0.18 | air |  |
| 7 | 7.494 | 3.51 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -6.731 | 0.1 | air | asphere |
| 9 | 8.184 | 2.6 | 1.61800 / 63.33 | element 5 |
| 10 | -9.417 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 5.248 | 1.23 | air |  |
| 12 | infinity | 1.08 | air | stop |
| 13 | -8.120 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 263.853 | 2.25 | 1.61800 / 63.33 | element 8 |
| 15 | -8.897 | 0.05 | air |  |
| 16 | 14.031 | 3.32 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -8.260 | 0.05 | air | asphere |
| 18 | 16.860 | 1.79 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 32.221 | 0.8 | air | asphere |
| 20 | 38.453 | 0.5 | 1.58364 / 30.30 | element 11, asphere |
| 21 | 8.351 | 3.63 | air | asphere |
| 22 | 6.933 | 2.65 | 1.63490 / 23.88 | element 12, asphere |
| 23 | 26.183 | 4.93 | air |  |
| 24 | -6.000 | 0.5 | 1.53368 / 55.90 | element 13 |
| 25 | 12.318 | 2.01 | air | asphere |
| 26 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 1.99427E-04 | 0 |
| 3 | 0 | -3.99767E-04 | 0 |
| 7 | 0 | -2.57298E-04 | 0 |
| 8 | 0 | 4.27793E-04 | 0 |
| 16 | 0 | -2.36647E-04 | 0 |
| 17 | 0 | -2.67152E-05 | 0 |
| 18 | 0 | 2.23589E-09 | 0 |
| 19 | 0 | -2.43051E-09 | 0 |
| 20 | 0 | -1.76676E-04 | 0 |
| 21 | 0 | -4.1681E-04 | 0 |
| 22 | 0 | -2.89542E-04 | 0 |
| 25 | 0 | -8.7689E-04 | 6.34071E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | TABLE-US-00081 or the text next to it |
| m | magnification |  | -2 |  | 0.008 | printed | TABLE-US-00081 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -38.01 | mm | 0.228 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 8.01 | mm | 0.0481 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | -8.77 | mm | 0.0526 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 7.77 | mm | 0.0466 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 7.51 | mm | 0.0451 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -4.59 | mm | 0.0275 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -10.92 | mm | 0.0655 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 13.97 | mm | 0.0838 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 11.01 | mm | 0.0661 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 68.51 | mm | 0.411 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -18.39 | mm | 0.11 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | 14.1 | mm | 0.0846 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -7.49 | mm | 0.0449 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.0, 0.05 and 0.12
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 2.5 mm, object height 1.9
  mm, diameter of the stop 4.32 mm, greatest angle of a central ray at the image 21.91 degrees. This
  file gives 2.50, 1.94, 4.28 (filled by the rays at the printed numerical aperture) and 22.1.
