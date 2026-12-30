# Microscope objective for a close object, 13 elements, 4.06 mm, magnification 2.55, NA 0.43

- lens: US9151937B2/table-25
- source: US9151937B2
- example: TABLE-US-00025 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.06
- numerical_aperture: 0.43
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 4.06 mm, the magnification
-2.55 and the numerical aperture on the side of the object 0.43.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 11.4952 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.43.
- Field: object heights up to 1.9294.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.463 | 2.9 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -21.826 | 0.1 | air | asphere |
| 3 | -115.439 | 0.7 | 1.65412 / 39.68 | element 2 |
| 4 | 19.615 | 0.71 | air |  |
| 5 | 22.162 | 3.86 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -24.111 | 0.1 | air |  |
| 7 | 34.797 | 3.13 | 1.49700 / 81.61 | element 4 |
| 8 | -16.663 | 0.1 | air | asphere |
| 9 | -45.805 | 3.04 | 1.61800 / 63.33 | element 5 |
| 10 | -9.473 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 97.538 | 0.68 | air |  |
| 12 | infinity | 0.42 | air | stop |
| 13 | 213.328 | 0.7 | 1.90366 / 31.32 | element 7 |
| 14 | 9.662 | 3.29 | 1.61800 / 63.33 | element 8 |
| 15 | -95.685 | 0.1 | air |  |
| 16 | 11.359 | 4.5 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 192.634 | 12.2 | air | asphere |
| 18 | -46.287 | 0.7 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 55.888 | 3.89 | air | asphere |
| 20 | 15.242 | 3.43 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -12.872 | 3.53 | air | asphere |
| 22 | -9.883 | 0.7 | 1.49700 / 81.61 | element 12, asphere |
| 23 | 10.330 | 2.47 | air | asphere |
| 24 | -8.858 | 0.47 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 38.821 | 2.5 | air | asphere |
| 26 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -8.60855E-06 | 0 |
| 2 | 0 | 5.67857E-05 | 0 |
| 5 | -0.732 | 8.88649E-05 | 0 |
| 8 | 0 | 9.71863E-05 | 0 |
| 16 | -0.579 | 3.62332E-05 | 0 |
| 17 | 0 | -4.68359E-05 | 0 |
| 18 | 0 | -3.90596E-04 | 0 |
| 19 | 0 | 5.65832E-09 | 0 |
| 20 | 0 | 1.29627E-04 | 0 |
| 21 | 0 | 2.61604E-04 | 0 |
| 22 | 0 | 6.73337E-11 | 0 |
| 23 | 0 | -2.85935E-10 | 0 |
| 24 | 0 | -1.78374E-11 | 0 |
| 25 | 0 | -1.17807E-03 | -1.38777E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.06 | mm | 0.0162 | printed | TABLE-US-00025 or the text next to it |
| m | magnification |  | -2.55 |  | 0.01 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.8 | mm | 0.0948 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -25.58 | mm | 0.153 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 23.9 | mm | 0.143 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 23.14 | mm | 0.139 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 18.73 | mm | 0.112 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -11.95 | mm | 0.0717 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -11.22 | mm | 0.0673 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 14.37 | mm | 0.0862 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 24.09 | mm | 0.145 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -50.83 | mm | 0.305 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 12.52 | mm | 0.0751 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -10.05 | mm | 0.0603 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -13.47 | mm | 0.0808 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 2.96, 0.11 and 0.23
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 11.5 mm, object height 1.9
  mm, diameter of the stop 11.77 mm, greatest angle of a central ray at the image 20.97 degrees.
  This file gives 11.50, 1.93, 11.83 (filled by the rays at the printed numerical aperture) and
  21.0.
