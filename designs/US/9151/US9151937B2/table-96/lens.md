# Microscope objective for a close object, 14 elements, 3.71 mm, magnification 2, NA 0.32

- lens: US9151937B2/table-96
- source: US9151937B2
- example: TABLE-US-00096 in text.md
- type: microscope objective
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.71
- numerical_aperture: 0.32
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 14 elements and 8 aspheric surfaces. The focal length is 3.71
mm, the magnification -2 and the numerical aperture on the side of the object 0.32.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.0133 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.32.
- Field: object heights up to 1.935.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.000 | 2.16 | 1.53368 / 55.90 | element 1 |
| 2 | -5.934 | 0.1 | air | asphere |
| 3 | 33.139 | 2.32 | 1.84666 / 23.77 | element 2, asphere |
| 4 | -9.292 | 0.1 | air |  |
| 5 | -191.804 | 1.74 | 1.49700 / 81.61 | element 3 |
| 6 | -17.291 | 2 | air |  |
| 7 | -5.386 | 0.5 | 1.60999 / 27.48 | element 4 |
| 8 | -11.263 | 0 | 1001 / -3.45 | diffractive layer |
| 9 | -11.262658 | 0.2 | 1.63762 / 34.21 | element 5 |
| 10 | 23.280 | 0.72 | air |  |
| 11 | 30.025 | 2.34 | 1.61800 / 63.33 | element 6 |
| 12 | -4.979 | 0.7 | 1.72047 / 34.71 | element 7 |
| 13 | -10.584 | 0.1 | air |  |
| 14 | infinity | 1.07 | air | stop |
| 15 | -11.693 | 0.7 | 1.72047 / 34.71 | element 8 |
| 16 | 12.173 | 2.75 | 1.61800 / 63.33 | element 9 |
| 17 | -10.862 | 0.05 | air |  |
| 18 | 10.882 | 3.39 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -11.666 | 2.6 | air | asphere |
| 20 | 8.928 | 1.63 | 1.58364 / 30.30 | element 11, asphere |
| 21 | 6.663 | 4.22 | air | asphere |
| 22 | 12.130 | 2.64 | 1.63490 / 23.88 | element 12, asphere |
| 23 | -24.243 | 2.64 | air |  |
| 24 | -50.390 | 0.5 | 1.53368 / 55.90 | element 13 |
| 25 | 5.177 | 2.62 | air |  |
| 26 | -6.111 | 0.5 | 1.53368 / 55.90 | element 14 |
| 27 | -7309.424 | 1.1 | air | asphere |
| 28 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 29 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 2.52174E-05 | 0 |
| 3 | 0 | 8.68592E-05 | 0 |
| 18 | 0 | -2.5635E-04 | 0 |
| 19 | 0 | 1.10244E-04 | 0 |
| 20 | 0 | -1.71924E-05 | 0 |
| 21 | 0 | 4.70589E-05 | 0 |
| 22 | 0 | -4.16768E-05 | 0 |
| 27 | 0 | -1.84423E-03 | -2.68348E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00096 or the text next to it |
| m | magnification |  | -2 |  | 0.008 | printed | TABLE-US-00096 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 42.78 | mm | 0.257 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 8.79 | mm | 0.0527 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 38.11 | mm | 0.229 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | 7.09 | mm | 0.0425 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -13.77 | mm | 0.0826 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | -8.18 | mm | 0.0491 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 9.73 | mm | 0.0584 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 11.92 | mm | 0.0715 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -61.27 | mm | 0.368 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | 13.1 | mm | 0.0786 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -8.77 | mm | 0.0526 | printed | TABLE-US-00101 |
| f_element14 | focal length of element 14 in air |  | -11.46 | mm | 0.0688 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and checked by an AI: rays on the axis and off the axis meet at
  the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it.
- Surface 8 is a diffractive surface. The patent writes it as a layer without thickness and with
  index 1001 (ultra-high index method).
- The power of the layer is in the tiny difference between the radii of surfaces 8 and 9, which the
  patent prints with 3 decimals as equal (-11.263). The radius of surface 9 was calculated from the
  focal length of the first lens unit (8.77 mm in TABLE-US-00101) and from that of the whole lens.
  The two agree, and the result rounds to the printed value.
- TABLE-US-00101 prints rounded values for this example: working distance 2 mm, object height 1.9
  mm, diameter of the stop 5.76 mm, greatest angle of a central ray at the image 23.29 degrees. This
  file gives 2.01, 1.94, 5.30 (filled by the rays at the printed numerical aperture) and 23.4.
