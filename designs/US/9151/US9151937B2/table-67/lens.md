# Microscope objective for a close object, 13 elements, 12.29 mm, magnification 3.55, NA 0.6

- lens: US9151937B2/table-67
- source: US9151937B2
- example: TABLE-US-00067 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.29
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 12.29 mm, the magnification
-3.55 and the numerical aperture on the side of the object 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.2682 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.6.
- Field: object heights up to 3.0479.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.654 | 8.9 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -53.270 | 0.09 | air | asphere |
| 3 | 32.497 | 7.73 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -18.865 | 0.05 | air | asphere |
| 5 | 609.908 | 0.55 | 1.58364 / 30.30 | element 3, asphere |
| 6 | 43.689 | 0.05 | air | asphere |
| 7 | 13.655 | 8.7 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -30.942 | 0.05 | air | asphere |
| 9 | 54.201 | 6.26 | 1.61800 / 63.33 | element 5 |
| 10 | -13.279 | 0.5 | 1.72047 / 34.71 | element 6 |
| 11 | 21.817 | 2.42 | air |  |
| 12 | infinity | 1.14 | air | stop |
| 13 | -31.961 | 0.52 | 1.72047 / 34.71 | element 7 |
| 14 | 25.513 | 4.08 | 1.61800 / 63.33 | element 8 |
| 15 | -33.246 | 0.15 | air |  |
| 16 | 18.998 | 8.4 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -27.856 | 12.95 | air | asphere |
| 18 | -14.193 | 8.09 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -19.094 | 4.04 | air | asphere |
| 20 | -13.249 | 10.54 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -10.558 | 4.39 | air | asphere |
| 22 | -22.376 | 5.26 | 1.63490 / 23.88 | element 12, asphere |
| 23 | -37.463 | 0.05 | air | asphere |
| 24 | 10.448 | 8.01 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 5.391 | 8.22 | air | asphere |
| 26 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 8.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.075 | -3.07742E-04 | 9.46748E-06 | -3.95246E-07 | 0 |
| 2 | 0.243 | -2.62486E-04 | 1.05472E-06 | -1.12886E-08 | 0 |
| 3 | -0.422 | 1.05645E-05 | 4.99657E-08 | 2.12551E-10 | 0 |
| 4 | -2.716 | 1.0264E-05 | 3.3692E-07 | -5.29009E-10 | 0 |
| 5 | -1981.989 | -2.50643E-06 | -1.03156E-08 | 0 | 0 |
| 6 | 0.024 | 3.45165E-06 | -4.51348E-11 | 0 | 0 |
| 7 | -2.412 | -1.5125E-05 | -7.89064E-08 | 6.63287E-10 | 0 |
| 8 | 1.432 | -1.17703E-05 | 2.10026E-08 | 1.62417E-10 | 0 |
| 16 | -1.632 | -6.09995E-06 | 2.72227E-08 | -7.60562E-11 | 0 |
| 17 | 0.162 | -9.42741E-06 | -1.49326E-08 | 6.00257E-11 | 0 |
| 18 | 0.151 | 1.94021E-06 | 1.05693E-07 | 8.44621E-10 | 0 |
| 19 | -2.829 | 3.81519E-06 | -6.91852E-08 | 2.58538E-10 | 0 |
| 20 | -0.623 | -2.50444E-06 | -3.72162E-08 | -1.04792E-09 | 0 |
| 21 | -1.166 | 2.08328E-05 | -9.68055E-08 | -1.11067E-10 | 0 |
| 22 | -30.999 | 2.88686E-05 | -9.73152E-08 | -4.06882E-10 | 1.90801E-13 |
| 23 | -1.442 | -1.86838E-05 | -1.59948E-08 | -2.14349E-11 | -4.13529E-13 |
| 24 | -4.203 | -1.26702E-04 | 3.03286E-07 | 8.9865E-10 | -3.27718E-12 |
| 25 | -1.867 | -1.38264E-04 | 1.20863E-06 | -5.84639E-09 | 1.3925E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.29 | mm | 0.0492 | printed | TABLE-US-00067 or the text next to it |
| m | magnification |  | -3.55 |  | 0.014 | printed | TABLE-US-00067 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -30.2 | mm | 0.181 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 19.97 | mm | 0.12 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | -80.66 | mm | 0.484 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 20.38 | mm | 0.122 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 17.89 | mm | 0.107 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -11.39 | mm | 0.0683 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -19.62 | mm | 0.118 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 24 | mm | 0.144 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 24.17 | mm | 0.145 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -241.88 | mm | 1.45 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 36.44 | mm | 0.219 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -101.22 | mm | 0.607 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -46.52 | mm | 0.279 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 10.49, 4.01 and 0.46
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 2.27 mm, object height 3
  mm, diameter of the stop 16.5 mm, greatest angle of a central ray at the image 12.17 degrees. This
  file gives 2.27, 3.05, 16.37 (filled by the rays at the printed numerical aperture) and 12.2.
