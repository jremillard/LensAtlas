# Microscope objective for a close object, 14 elements, 7.83 mm, magnification 1.34, NA 0.23

- lens: US9964742B2/table-76
- source: US9964742B2
- example: TABLE-US-00076 in text.md
- type: microscope objective
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.83
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 14 elements. The focal length is 7.83 mm, the magnification
-1.34 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4.5826 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 5.5672.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.594 | 2.71 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -15.141 | 0.05 | air | asphere |
| 3 | 22.089 | 3.91 | 1.84666 / 23.77 | element 2, asphere |
| 4 | -18.712 | 2.7 | air | asphere |
| 5 | -17.254 | 1.1 | 1.58364 / 30.30 | element 3, asphere |
| 6 | 34.657 | 0.11 | air | asphere |
| 7 | 12.140 | 3.83 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -10.668 | 1.93 | air | asphere |
| 9 | -37.991 | 1.88 | 1.61800 / 63.33 | element 5 |
| 10 | -6.858 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 12.533 | 3.26 | air |  |
| 12 | infinity | 0.31 | air | stop |
| 13 | -25.651 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 12.946 | 2.21 | 1.61800 / 63.33 | element 8 |
| 15 | -21.372 | 0.05 | air |  |
| 16 | 25.619 | 3.07 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -16.426 | 0.05 | air | asphere |
| 18 | 23.987 | 3.45 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -18.969 | 0.05 | air | asphere |
| 20 | -67.273 | 1.1 | 1.58364 / 30.30 | element 11, asphere |
| 21 | 23.516 | 0.82 | air | asphere |
| 22 | 23.296 | 3.1 | 1.63490 / 23.88 | element 12, asphere |
| 23 | -29.511 | 11.11 | air | asphere |
| 24 | -16.767 | 0.5 | 1.53368 / 55.90 | element 13, asphere |
| 25 | -22.808 | 1.74 | air | asphere |
| 26 | -7.454 | 0.5 | 1.53368 / 55.90 | element 14, asphere |
| 27 | 39.382 | 2 | air | asphere |
| 28 | infinity | 0.4 | 1.51640 / 65.06 | filter or cover glass |
| 29 | infinity | 2.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.337 | 7.81336E-05 | 7.26382E-07 | 2.76889E-08 | 0 |
| 2 | -12.283 | 1.65761E-04 | -4.78004E-06 | 1.77405E-08 | 0 |
| 3 | -0.001 | 2.82582E-06 | 6.40852E-09 | 4.3375E-09 | 0 |
| 4 | -3.772 | 3.7582E-05 | 3.81325E-07 | -1.37171E-09 | 0 |
| 5 | 0 | 7.52926E-05 | -1.78578E-06 | -1.36686E-08 | 0 |
| 6 | 0 | -5.68162E-05 | -5.39505E-07 | -3.4665E-08 | 0 |
| 7 | -2.416 | -3.38395E-05 | -3.57963E-07 | 2.59868E-08 | 0 |
| 8 | -4.028 | 2.6689E-05 | 7.32902E-07 | 2.65023E-08 | 0 |
| 16 | -0.019 | 8.97367E-05 | -1.03233E-06 | 7.72299E-09 | 0 |
| 17 | -1.855 | 1.90242E-05 | -6.72839E-07 | 0 | 0 |
| 18 | 0 | 9.30171E-06 | 3.12746E-07 | 0 | 0 |
| 19 | -1.268 | -1.75825E-05 | -1.2424E-07 | 6.25523E-09 | 0 |
| 20 | 0 | -2.42353E-06 | -2.1599E-06 | 7.78426E-09 | 0 |
| 21 | 0 | 2.55273E-05 | -1.61257E-08 | 0 | 0 |
| 22 | -7.622 | -3.41674E-06 | -3.51619E-08 | 5.04095E-09 | -4.72437E-11 |
| 23 | 0 | -8.3063E-05 | 3.95126E-08 | 3.41864E-09 | -2.19047E-11 |
| 24 | 0 | -6.73311E-04 | 3.53688E-06 | 6.26103E-08 | -2.8337E-09 |
| 25 | -31.496 | -2.0399E-04 | -1.56737E-06 | -7.81513E-08 | 0 |
| 26 | 0 | 4.15201E-04 | -1.51111E-06 | 1.73325E-09 | 0 |
| 27 | -182.577 | -7.13102E-04 | 1.05027E-05 | -1.26316E-07 | -4.92836E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.83 | mm | 0.0313 | printed | TABLE-US-00076 or the text next to it |
| m | magnification |  | -1.34 |  | 0.0054 | printed | TABLE-US-00076 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -24.61 | mm | 0.148 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 12.51 | mm | 0.0751 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | -19.58 | mm | 0.117 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 12.1 | mm | 0.0726 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 13.24 | mm | 0.0794 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -6.06 | mm | 0.0364 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -11.85 | mm | 0.0711 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 13.37 | mm | 0.0802 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 20.64 | mm | 0.124 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 21.9 | mm | 0.131 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -29.72 | mm | 0.178 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | 20.98 | mm | 0.126 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -122.15 | mm | 0.733 | printed | TABLE-US-00101 |
| f_element14 | focal length of element 14 in air |  | -11.7 | mm | 0.0702 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 3.21, 0.52 and 0.16
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 4.57 mm, object height 5.6
  mm, diameter of the stop 7.44 mm, greatest angle of a central ray at the image 24.82 degrees. This
  file gives 4.58, 5.57, 7.55 (filled by the rays at the printed numerical aperture) and 24.8.
