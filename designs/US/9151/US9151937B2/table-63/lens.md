# Microscope objective for a close object, 11 elements, 4.98 mm, magnification 3.56, NA 0.6

- lens: US9151937B2/table-63
- source: US9151937B2
- example: TABLE-US-00063 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.98
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 4.98 mm, the magnification
-3.56 and the numerical aperture on the side of the object 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.8821 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.6.
- Field: object heights up to 1.3343.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.039 | 4.91 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -17.920 | 0.05 | air | asphere |
| 3 | 15.584 | 4.58 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -12.462 | 0.05 | air | asphere |
| 5 | 6.979 | 3.28 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -19.498 | 0.05 | air | asphere |
| 7 | 39.995 | 2.5 | 1.61800 / 63.33 | element 4 |
| 8 | -7.177 | 0.5 | 1.72047 / 34.71 | element 5 |
| 9 | 9.843 | 0.8 | air |  |
| 10 | infinity | 0.58 | air | stop |
| 11 | -13.844 | 0.5 | 1.72047 / 34.71 | element 6 |
| 12 | 9.243 | 2.44 | 1.61800 / 63.33 | element 7 |
| 13 | -20.574 | 0.05 | air |  |
| 14 | 10.818 | 3.74 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -12.062 | 13.98 | air | asphere |
| 16 | -6.434 | 6.53 | 1.58364 / 30.30 | element 9, asphere |
| 17 | -5.371 | 3.16 | air | asphere |
| 18 | -11.488 | 1.97 | 1.63490 / 23.88 | element 10, asphere |
| 19 | -18.115 | 0.27 | air | asphere |
| 20 | 5.193 | 3.81 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 2.478 | 4.35 | air | asphere |
| 22 | infinity | 0.26 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 0.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -7.688 | -5.30828E-03 | 1.00779E-03 | -3.13102E-04 | 0 |
| 2 | 9.824 | -1.93476E-03 | 2.83575E-05 | -1.27395E-06 | 0 |
| 3 | -1.316 | 3.98817E-05 | 1.75107E-07 | 2.54238E-08 | 0 |
| 4 | -5.068 | 1.22657E-04 | 6.73445E-06 | -1.01603E-07 | 0 |
| 5 | -2.319 | -8.13599E-05 | -6.40124E-06 | 1.43467E-07 | 0 |
| 6 | 3.388 | -1.26292E-04 | -1.2741E-06 | 9.0179E-08 | 0 |
| 14 | -2.381 | -1.37296E-04 | 1.42467E-06 | -9.01579E-09 | 0 |
| 15 | -0.582 | -2.02116E-05 | -1.1401E-06 | -9.41687E-09 | 0 |
| 16 | -0.049 | -2.66503E-04 | 1.3762E-05 | -2.75338E-07 | 0 |
| 17 | -1.101 | 2.02237E-04 | -2.08688E-06 | -2.48953E-08 | 0 |
| 18 | -33.992 | 2.88723E-04 | -5.74254E-06 | -5.45486E-08 | -8.25069E-11 |
| 19 | -1.062 | -1.89497E-04 | -2.28174E-07 | -1.72532E-08 | -3.24889E-10 |
| 20 | -4.642 | -1.21065E-03 | 1.21481E-05 | 1.80222E-07 | -1.84008E-09 |
| 21 | -1.845 | -8.86076E-04 | 4.64728E-05 | -1.48831E-06 | 2.99535E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.98 | mm | 0.0199 | printed | TABLE-US-00063 or the text next to it |
| m | magnification |  | -3.56 |  | 0.014 | printed | TABLE-US-00063 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -25.76 | mm | 0.155 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 11.65 | mm | 0.0699 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 10.78 | mm | 0.0647 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 10.05 | mm | 0.0603 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -5.69 | mm | 0.0341 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -7.62 | mm | 0.0457 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 10.65 | mm | 0.0639 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 12.13 | mm | 0.0728 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 17.05 | mm | 0.102 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -55.91 | mm | 0.335 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -17.38 | mm | 0.104 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.76, 0.88 and 0.79
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 0.88 mm, object height 1.3
  mm, diameter of the stop 7.54 mm, greatest angle of a central ray at the image 14.58 degrees. This
  file gives 0.88, 1.33, 7.49 (filled by the rays at the printed numerical aperture) and 14.6.
