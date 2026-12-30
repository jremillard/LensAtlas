# Microscope objective for a close object, 10 elements, 5.6 mm, magnification 2.54, NA 0.42

- lens: US9151937B2/table-84
- source: US9151937B2
- example: TABLE-US-00084 in text.md
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.6
- numerical_aperture: 0.42
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 10 elements. The focal length is 5.6 mm, the magnification
-2.54 and the numerical aperture on the side of the object 0.42.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3.4832 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.42.
- Field: object heights up to 1.1102.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.522 | 3.32 | 1.49700 / 81.54 | element 1 |
| 2 | -4.753 | 0.7 | 1.72047 / 34.71 | element 2 |
| 3 | -6.534 | 0.05 | air |  |
| 4 | -11.725 | 1.03 | 1.53368 / 55.90 | element 3, asphere |
| 5 | -2.515 | 0.35 | air | asphere |
| 6 | 2.408 | 1.07 | 1.58364 / 30.30 | element 4, asphere |
| 7 | 1.032 | 1.34 | air | asphere |
| 8 | infinity | -0.63 | air | stop |
| 9 | 2.834 | 1.69 | 1.49700 / 81.54 | element 5, asphere |
| 10 | -7.273 | 0.11 | air | asphere |
| 11 | -52.231 | 0.42 | 1.58364 / 30.30 | element 6, asphere |
| 12 | 3.627 | 2.78 | air | asphere |
| 13 | -10.317 | 0.64 | 1.53368 / 55.90 | element 7, asphere |
| 14 | -20.884 | 0.43 | air | asphere |
| 15 | 36.783 | 0.98 | 1.58364 / 30.30 | element 8, asphere |
| 16 | 70.302 | 0.36 | air | asphere |
| 17 | -113.857 | 2.13 | 1.53368 / 55.90 | element 9, asphere |
| 18 | -2.520 | 0.73 | air | asphere |
| 19 | 5.467 | 1.41 | 1.53368 / 55.90 | element 10, asphere |
| 20 | 1.773 | 3 | air | asphere |
| 21 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 22 | infinity | 2.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -2.346 | -5.47816E-04 | -1.852E-05 | -1.11713E-06 |
| 5 | -4.656 | -1.45735E-03 | 1.26259E-04 | -9.07838E-07 |
| 6 | -0.427 | -1.37657E-02 | 1.04387E-03 | -1.43077E-04 |
| 7 | -1.871 | 1.08273E-02 | -1.21053E-04 | -1.09274E-04 |
| 9 | -1.286 | -9.36741E-04 | 5.67573E-04 | 9.10428E-05 |
| 10 | -2.245 | -4.60559E-03 | 8.95601E-04 | 6.69421E-06 |
| 11 | -934.669 | -1.82784E-02 | 2.13051E-03 | -1.14784E-04 |
| 12 | -5.112 | -4.07687E-04 | -4.69186E-04 | 1.51357E-04 |
| 13 | -0.526 | -3.38283E-04 | 3.66199E-05 | 6.67864E-06 |
| 14 | -0.958 | 2.56611E-04 | -1.9795E-05 | -3.52754E-07 |
| 15 | -0.461 | -4.0673E-05 | 6.44269E-06 | -9.11321E-07 |
| 16 | -633.16 | -8.54163E-03 | 7.7031E-04 | -2.24802E-05 |
| 17 | -9931.442 | -9.69825E-03 | 9.38022E-04 | -3.70711E-05 |
| 18 | -3.263 | -3.49796E-03 | 2.98375E-04 | -1.72732E-05 |
| 19 | 0.012 | -2.75744E-03 | 1.27065E-04 | -1.14029E-05 |
| 20 | -2.861 | -1.60534E-03 | 1.89038E-04 | -1.72789E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.6 | mm | 0.0224 | printed | TABLE-US-00084 or the text next to it |
| m | magnification |  | -2.54 |  | 0.01 | printed | TABLE-US-00084 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 6.78, 2.86 and 0.45 micrometers.
