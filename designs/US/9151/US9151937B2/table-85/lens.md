# Microscope objective for a close object, 11 elements, 6.09 mm, magnification 2.58, NA 0.4

- lens: US9151937B2/table-85
- source: US9151937B2
- example: TABLE-US-00085 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.09
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 6.09 mm, the magnification
-2.58 and the numerical aperture on the side of the object 0.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3.5947 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.4.
- Field: object heights up to 1.1085.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.514 | 1.29 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -11.922 | 0.05 | air | asphere |
| 3 | 5.778 | 1.67 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -29.284 | 0.05 | air | asphere |
| 5 | 4.017 | 1.87 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -15.570 | 0.05 | air | asphere |
| 7 | 34.714 | 1.69 | 1.61800 / 63.33 | element 4 |
| 8 | -3.637 | 0.5 | 1.72047 / 34.71 | element 5 |
| 9 | 6.126 | 0.5 | air |  |
| 10 | infinity | 0.57 | air | stop |
| 11 | -4.026 | 0.5 | 1.72047 / 34.71 | element 6 |
| 12 | 6.286 | 2.41 | 1.61800 / 63.33 | element 7 |
| 13 | -4.605 | 0.05 | air |  |
| 14 | 4.993 | 3.09 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -10.575 | 4.34 | air | asphere |
| 16 | -3.072 | 0.5 | 1.58364 / 30.30 | element 9, asphere |
| 17 | 12.916 | 3.27 | air | asphere |
| 18 | 34.808 | 2.4 | 1.63490 / 23.88 | element 10, asphere |
| 19 | -5.789 | 0.05 | air | asphere |
| 20 | 5.466 | 3.3 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 2.769 | 2 | air | asphere |
| 22 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 1.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -12.202 | 1.84539E-03 | 3.7279E-04 | -1.11934E-05 | 0 |
| 2 | -1.452 | 1.42284E-04 | -2.93804E-05 | 1.26134E-05 | 0 |
| 3 | -0.043 | 2.43901E-04 | -5.83025E-06 | 2.13535E-06 | 0 |
| 4 | -234.585 | 3.56864E-04 | 4.51097E-05 | 6.12625E-07 | 0 |
| 5 | -2.94 | -8.89164E-04 | -7.32674E-05 | -4.90767E-06 | 0 |
| 6 | 4.395 | 2.86421E-05 | -8.09298E-05 | -2.56197E-06 | 0 |
| 14 | -0.616 | -4.85884E-04 | -3.21813E-06 | -2.60788E-07 | 0 |
| 15 | 0.121 | 3.77898E-05 | -2.13024E-05 | 5.5809E-07 | 0 |
| 16 | -0.444 | 2.49937E-03 | -2.65748E-05 | -3.54361E-06 | 0 |
| 17 | 0 | 1.5349E-03 | 1.15188E-04 | -1.26803E-05 | 0 |
| 18 | -55.238 | -4.6382E-04 | -5.2303E-05 | 4.9787E-07 | 3.80003E-08 |
| 19 | -0.135 | 7.414E-05 | 7.36376E-06 | -1.55794E-06 | 3.62379E-08 |
| 20 | -1.532 | -8.00176E-04 | 6.1399E-05 | 2.02773E-06 | -7.50573E-10 |
| 21 | -0.303 | -7.75557E-03 | 1.59034E-05 | -1.60847E-06 | -3.30506E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.09 | mm | 0.0244 | printed | TABLE-US-00085 or the text next to it |
| m | magnification |  | -2.58 |  | 0.01 | printed | TABLE-US-00085 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20.67 | mm | 0.124 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 7.74 | mm | 0.0464 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 6.64 | mm | 0.0398 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 5.42 | mm | 0.0325 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -3.1 | mm | 0.0186 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -3.34 | mm | 0.02 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 4.7 | mm | 0.0282 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 7.31 | mm | 0.0439 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | -4.2 | mm | 0.0252 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 8 | mm | 0.048 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -18.3 | mm | 0.11 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.59, 0.02 and 0.47
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 3.6 mm, object height 1.1
  mm, diameter of the stop 3.92 mm, greatest angle of a central ray at the image 10.12 degrees. This
  file gives 3.59, 1.11, 3.94 (filled by the rays at the printed numerical aperture) and 10.1.
