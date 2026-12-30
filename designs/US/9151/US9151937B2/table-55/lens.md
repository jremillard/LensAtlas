# Microscope objective for a close object, 12 elements, 12.36 mm, magnification 1.1, NA 0.23

- lens: US9151937B2/table-55
- source: US9151937B2
- example: TABLE-US-00055 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.36
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 12.36 mm, the magnification
-1.1 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 33.8174 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.23.
- Field: object heights up to 4.4727.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.913 | 2.07 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 31.151 | 0.3 | air | asphere |
| 3 | 17.097 | 6.09 | 1.49700 / 81.61 | element 2, asphere |
| 4 | -111.014 | 0.1 | air |  |
| 5 | 16.382 | 3.66 | 1.49700 / 81.61 | element 3 |
| 6 | 76.965 | 0.1 | air | asphere |
| 7 | 12.471 | 5.23 | 1.61800 / 63.33 | element 4 |
| 8 | -19.985 | 0.7 | 1.72047 / 34.71 | element 5 |
| 9 | 10.437 | 1.53 | air |  |
| 10 | infinity | -0.4 | air | stop |
| 11 | 15.326 | 0.7 | 1.90366 / 31.32 | element 6 |
| 12 | 5.760 | 2.24 | 1.61800 / 63.33 | element 7 |
| 13 | 7.466 | 0.1 | air |  |
| 14 | 5.529 | 3.2 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -250.000 | 0.93 | air |  |
| 16 | -31.020 | 1.06 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 6.332 | 2.81 | air | asphere |
| 18 | 13.296 | 4.02 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -8.640 | 0.8 | air | asphere |
| 20 | -7.506 | 4.48 | 1.53368 / 55.90 | element 11, asphere |
| 21 | -8.795 | 0.39 | air | asphere |
| 22 | -11.302 | 2 | 1.53368 / 55.90 | element 12 |
| 23 | 23.373 | 2.15 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 9.25518E-06 | 0 |
| 2 | 0 | 8.47403E-06 | 0 |
| 3 | -0.2 | 2.8937E-06 | 0 |
| 6 | 0 | 6.07603E-05 | 0 |
| 14 | -0.579 | 2.14569E-05 | 8.56596E-07 |
| 16 | 0 | -1.21434E-05 | 0 |
| 17 | 0 | 1.82906E-06 | 0 |
| 18 | 0 | -5.24617E-05 | 0 |
| 19 | 0 | -1.13335E-06 | 0 |
| 20 | 0 | 1.01208E-05 | 0 |
| 21 | 0 | -2.49639E-05 | 0 |
| 23 | 0 | -2.94354E-05 | -6.86427E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.36 | mm | 0.0494 | printed | TABLE-US-00055 or the text next to it |
| m | magnification |  | -1.1 |  | 0.0044 | printed | TABLE-US-00055 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 154.11 | mm | 0.925 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 30.29 | mm | 0.182 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 41.05 | mm | 0.246 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 13.24 | mm | 0.0794 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -9.43 | mm | 0.0566 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -10.58 | mm | 0.0635 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 27.16 | mm | 0.163 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 10.93 | mm | 0.0656 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | -10.48 | mm | 0.0629 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 9.62 | mm | 0.0577 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 459.63 | mm | 2.76 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -13.99 | mm | 0.0839 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 2.67, 1.31 and 0.79
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 33.8 mm, object height 4.5
  mm, diameter of the stop 9 mm, greatest angle of a central ray at the image 16.01 degrees. This
  file gives 33.82, 4.47, 9.04 (filled by the rays at the printed numerical aperture) and 16.0.
