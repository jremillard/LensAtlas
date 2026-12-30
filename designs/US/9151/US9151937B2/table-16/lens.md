# Microscope objective for a close object, 10 elements, 10.48 mm, magnification 1.05, NA 0.18

- lens: US9151937B2/table-16
- source: US9151937B2
- example: TABLE-US-00016 in text.md
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.48
- numerical_aperture: 0.18
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 10 elements. The focal length is 10.48 mm, the magnification
-1.05 and the numerical aperture on the side of the object 0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.9828 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.18.
- Field: object heights up to 4.6857.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.490 | 2.9 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 1042.481 | 0.1 | air | asphere |
| 3 | 32.397 | 3.52 | 1.49700 / 81.61 | element 2 |
| 4 | -23.206 | 0.1 | air |  |
| 5 | 14.648 | 3.55 | 1.49700 / 81.61 | element 3 |
| 6 | -33.420 | 0.1 | air | asphere |
| 7 | 11.152 | 3.61 | 1.61800 / 63.33 | element 4 |
| 8 | -8.805 | 0.7 | 1.72047 / 34.71 | element 5 |
| 9 | 5.456 | 0.96 | air |  |
| 10 | infinity | 0.72 | air | stop |
| 11 | -9.368 | 0.7 | 1.90366 / 31.32 | element 6 |
| 12 | 58.101 | 4.03 | 1.61800 / 63.33 | element 7 |
| 13 | -11.863 | 1.16 | air |  |
| 14 | 22.578 | 4.5 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -10.017 | 1.59 | air | asphere |
| 16 | 33.644 | 3.89 | 1.58364 / 30.30 | element 9, asphere |
| 17 | -23.118 | 5.88 | air | asphere |
| 18 | -8.960 | 0.7 | 1.53368 / 55.90 | element 10, asphere |
| 19 | 13.998 | 3.7 | air | asphere |
| 20 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 21 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 9.48776E-05 | 0 |
| 2 | 0 | 1.31636E-04 | 0 |
| 6 | 0 | 4.63529E-05 | 0 |
| 14 | -0.579 | -8.09511E-05 | 0 |
| 15 | 0 | 1.88059E-05 | 0 |
| 16 | 0 | -7.81147E-05 | 0 |
| 17 | 0 | -1.26355E-05 | 0 |
| 18 | 0 | 2.7508E-04 | 0 |
| 19 | 0 | -4.02076E-04 | 6.67549E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.48 | mm | 0.0419 | printed | TABLE-US-00016 or the text next to it |
| m | magnification |  | -1.05 |  | 0.0042 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 54.82 | mm | 0.329 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 27.79 | mm | 0.167 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 21.01 | mm | 0.126 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 8.55 | mm | 0.0513 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -4.58 | mm | 0.0275 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -8.88 | mm | 0.0533 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 16.3 | mm | 0.0978 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 14.63 | mm | 0.0878 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 24.09 | mm | 0.145 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -10.13 | mm | 0.0608 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 3.49, 0.24 and 0.12
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 17 mm, object height 4.7
  mm, diameter of the stop 4.52 mm, greatest angle of a central ray at the image 18.67 degrees. This
  file gives 16.98, 4.69, 4.50 (filled by the rays at the printed numerical aperture) and 18.7.
