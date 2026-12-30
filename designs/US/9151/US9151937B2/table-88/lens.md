# Microscope objective for a close object, 11 elements, 1.99 mm, magnification 4.18, NA 0.75

- lens: US9151937B2/table-88
- source: US9151937B2
- example: TABLE-US-00088 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.99
- numerical_aperture: 0.75
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 1.99 mm, the magnification
-4.18 and the numerical aperture on the side of the object 0.75.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.6495 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.75.
- Field: object heights up to 0.5502.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.732 | 1.36 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -4.589 | 0.05 | air | asphere |
| 3 | 7.247 | 1.87 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -8.455 | 0.05 | air | asphere |
| 5 | 3.138 | 2.15 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -12.154 | 0.04 | air | asphere |
| 7 | -15.110 | 1.79 | 1.61800 / 63.33 | element 4 |
| 8 | -3.447 | 0.5 | 1.72047 / 34.71 | element 5 |
| 9 | 25.308 | 0.17 | air |  |
| 10 | infinity | -0.01 | air | stop |
| 11 | 110.943 | 0.5 | 1.72047 / 34.71 | element 6 |
| 12 | 4.107 | 2.6 | 1.61800 / 63.33 | element 7 |
| 13 | -9.964 | 0.05 | air |  |
| 14 | 5.280 | 2.65 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -11.739 | 3.54 | air | asphere |
| 16 | -3.025 | 2.06 | 1.58364 / 30.30 | element 9, asphere |
| 17 | -7.825 | 1.5 | air | asphere |
| 18 | -15.729 | 2.16 | 1.63490 / 23.88 | element 10, asphere |
| 19 | -5.597 | 0.34 | air | asphere |
| 20 | 3.756 | 3.64 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 1.383 | 2 | air | asphere |
| 22 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 1.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.227 | 1.03707E-03 | -3.66686E-03 | 2.8738E-03 | 0 |
| 2 | 3.573 | -1.72203E-02 | 2.19859E-03 | -3.34713E-04 | 0 |
| 3 | 0.001 | 6.91776E-04 | 2.83494E-05 | 8.43494E-09 | 0 |
| 4 | -16.058 | 5.58712E-04 | 1.20511E-04 | -1.10589E-06 | 0 |
| 5 | -3.338 | -9.15433E-04 | 1.68698E-05 | -5.04647E-06 | 0 |
| 6 | 10.493 | -4.85932E-04 | -8.48143E-07 | 2.8774E-06 | 0 |
| 14 | -0.972 | -9.54935E-04 | -1.60895E-05 | 9.62636E-07 | 0 |
| 15 | 0.853 | 7.88421E-05 | -7.27968E-05 | 1.26076E-06 | 0 |
| 16 | -0.842 | 4.87822E-03 | -3.71445E-04 | -1.52508E-05 | 0 |
| 17 | -1.191 | 3.67852E-03 | -5.93789E-05 | -5.04387E-06 | 0 |
| 18 | -144.172 | 1.13639E-03 | -4.17245E-04 | 1.97474E-05 | -9.49865E-07 |
| 19 | 0.008 | -8.04993E-04 | 1.17608E-05 | -2.70155E-06 | -3.55017E-08 |
| 20 | -2.462 | -6.02434E-03 | -6.10236E-07 | 4.06972E-05 | -1.3105E-06 |
| 21 | -0.99 | -3.54488E-02 | 4.28101E-03 | -2.94472E-04 | 1.55285E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.99 | mm | 0.00796 | printed | TABLE-US-00088 or the text next to it |
| m | magnification |  | -4.18 |  | 0.017 | printed | TABLE-US-00088 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.97 | mm | 0.102 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 6.44 | mm | 0.0386 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 5.26 | mm | 0.0316 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 6.83 | mm | 0.041 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -4.18 | mm | 0.0251 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -5.93 | mm | 0.0356 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 5.06 | mm | 0.0304 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 7.73 | mm | 0.0464 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | -10.04 | mm | 0.0602 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 12.64 | mm | 0.0758 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -8.79 | mm | 0.0527 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 19.01, 5.81 and 0.9
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 0.66 mm, object height 0.5
  mm, diameter of the stop 5.46 mm, greatest angle of a central ray at the image 15.86 degrees. This
  file gives 0.65, 0.55, 5.50 (filled by the rays at the printed numerical aperture) and 15.8.
