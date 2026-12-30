# Microscope objective for a close object, 16 elements, 3.98 mm, magnification 3.55, NA 0.62

- lens: US9151937B2/table-70
- source: US9151937B2
- example: TABLE-US-00070 in text.md
- type: microscope objective
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.98
- numerical_aperture: 0.62
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 16 elements. The focal length is 3.98 mm, the magnification
-3.55 and the numerical aperture on the side of the object 0.62.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.3485 from surface 1.
- Stop: surface 16.
- Numerical aperture at the object 0.62.
- Field: object heights up to 3.1099.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.987 | 5.12 | 1.85135 / 40.10 | element 1, asphere |
| 2 | 34.312 | 0.5 | air | asphere |
| 3 | 36.711 | 2.87 | 1.53366 / 55.96 | element 2, asphere |
| 4 | -92.469 | 0.2 | air | asphere |
| 5 | 26.612 | 4.74 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -11.451 | 0.05 | air | asphere |
| 7 | 45.611 | 2.06 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -54.045 | 0.2 | air | asphere |
| 9 | 33.570 | 3.44 | 1.63484 / 23.91 | element 5, asphere |
| 10 | -21.835 | 1.05 | air | asphere |
| 11 | -19.881 | 0.5 | 1.58360 / 30.33 | element 6, asphere |
| 12 | 20.272 | 0.52 | air | asphere |
| 13 | 29.888 | 5.28 | 1.49700 / 81.61 | element 7 |
| 14 | -9.919 | 0.5 | 1.72047 / 34.71 | element 8 |
| 15 | 2653.840 | 0.67 | air |  |
| 16 | infinity | 0 | air | stop |
| 17 | 22.326 | 5.73 | 1.53366 / 55.96 | element 9, asphere |
| 18 | -48.583 | 0.5 | air | asphere |
| 19 | -361.891 | 3.71 | 1.49700 / 81.61 | element 10 |
| 20 | -14.580 | 0.81 | 1.72047 / 34.71 | element 11 |
| 21 | 49.171 | 13.96 | 1.49700 / 81.61 | element 12 |
| 22 | -23.109 | 1.04 | air |  |
| 23 | 34.641 | 3.26 | 1.84666 / 23.78 | element 13, asphere |
| 24 | 68.766 | 8.81 | air | asphere |
| 25 | 14.872 | 7.26 | 1.53366 / 55.96 | element 14, asphere |
| 26 | -32.487 | 0.2 | air | asphere |
| 27 | 24.860 | 4.91 | 1.53366 / 55.96 | element 15, asphere |
| 28 | 5.064 | 10.91 | air | asphere |
| 29 | -6.358 | 3.04 | 1.53366 / 55.96 | element 16, asphere |
| 30 | -143.898 | 1 | air | asphere |
| 31 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 32 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.324 | -5.99284E-04 | -2.07443E-05 | -5.78774E-08 |
| 2 | -45.725 | -3.42295E-04 | -7.55261E-07 | -1.43674E-08 |
| 3 | -4.989 | 1.53046E-05 | -3.22204E-07 | 1.5298E-08 |
| 4 | 10 | -1.19884E-04 | 7.2004E-07 | 1.57561E-08 |
| 5 | 2.681 | 5.72765E-06 | -6.11721E-07 | 7.66294E-09 |
| 6 | -2.065 | 2.37171E-05 | 6.14576E-07 | 9.37247E-09 |
| 7 | 8.756 | -2.94464E-05 | -1.23697E-07 | 8.83931E-09 |
| 8 | -18.39 | 1.93047E-05 | 8.03884E-07 | -2.96453E-09 |
| 9 | 4.712 | 2.70731E-07 | 5.42517E-07 | -1.96572E-10 |
| 10 | 0.59 | 9.35359E-05 | 8.42783E-08 | 1.487E-09 |
| 11 | 1.834 | 2.94251E-05 | -5.71155E-08 | 8.02874E-09 |
| 12 | -8.347 | -9.71672E-05 | 9.03846E-09 | 5.98733E-09 |
| 17 | -0.493 | -1.13272E-05 | -1.7752E-07 | 1.69868E-09 |
| 18 | 0 | 4.90449E-05 | 8.80405E-08 | 2.05302E-12 |
| 23 | -0.34 | -4.99251E-06 | -1.15596E-07 | 5.65807E-10 |
| 24 | 0 | -2.71164E-05 | -5.85984E-08 | 5.28978E-10 |
| 25 | -1.287 | -5.62805E-05 | -7.66209E-08 | -1.46489E-09 |
| 26 | -28.138 | -8.59208E-06 | -1.62519E-07 | -5.25099E-10 |
| 27 | -11.343 | -9.45284E-05 | 8.98312E-07 | -3.28383E-09 |
| 28 | -1.166 | -2.25428E-04 | 2.61901E-06 | -9.6565E-09 |
| 29 | -0.771 | -1.76889E-04 | 3.16654E-06 | -5.43037E-08 |
| 30 | 0 | -3.96799E-04 | 8.5297E-07 | -2.37397E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0159 | printed | TABLE-US-00070 or the text next to it |
| m | magnification |  | -3.55 |  | 0.014 | printed | TABLE-US-00070 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23.63 | mm | 0.142 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 49.63 | mm | 0.298 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 16.8 | mm | 0.101 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 50.11 | mm | 0.301 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 21.35 | mm | 0.128 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -17.12 | mm | 0.103 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 15.68 | mm | 0.0941 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | -13.72 | mm | 0.0823 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 29.49 | mm | 0.177 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 30.46 | mm | 0.183 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -15.53 | mm | 0.0932 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | 33.8 | mm | 0.203 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | 78.99 | mm | 0.474 | printed | TABLE-US-00101 |
| f_element14 | focal length of element 14 in air |  | 20.19 | mm | 0.121 | printed | TABLE-US-00101 |
| f_element15 | focal length of element 15 in air |  | -13.04 | mm | 0.0782 | printed | TABLE-US-00101 |
| f_element16 | focal length of element 16 in air |  | -12.56 | mm | 0.0754 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 4.61, 0.75 and 0.17
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 1.35 mm, object height 3.1
  mm, diameter of the stop 15.1 mm, greatest angle of a central ray at the image 20.83 degrees. This
  file gives 1.35, 3.11, 15.15 (filled by the rays at the printed numerical aperture) and 20.8.
