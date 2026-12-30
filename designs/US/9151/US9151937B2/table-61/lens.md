# Microscope objective for a close object, 13 elements, 8.96 mm, magnification 3.57, NA 0.6

- lens: US9151937B2/table-61
- source: US9151937B2
- example: TABLE-US-00061 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.96
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 8.96 mm, the magnification
-3.57 and the numerical aperture on the side of the object 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.5437 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.6.
- Field: object heights up to 2.2213.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.586 | 6.54 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -38.013 | 0.08 | air | asphere |
| 3 | 23.658 | 5.62 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -13.749 | 0.05 | air | asphere |
| 5 | 483.930 | 0.5 | 1.58364 / 30.30 | element 3, asphere |
| 6 | 31.754 | 0.05 | air | asphere |
| 7 | 10.006 | 6.19 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -22.587 | 0.05 | air | asphere |
| 9 | 36.901 | 4.56 | 1.61800 / 63.33 | element 5 |
| 10 | -9.647 | 0.5 | 1.72047 / 34.71 | element 6 |
| 11 | 15.812 | 1.63 | air |  |
| 12 | infinity | 0.83 | air | stop |
| 13 | -23.387 | 0.5 | 1.72047 / 34.71 | element 7 |
| 14 | 18.752 | 3.04 | 1.61800 / 63.33 | element 8 |
| 15 | -24.584 | 0.12 | air |  |
| 16 | 13.844 | 5.92 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -20.251 | 9.46 | air | asphere |
| 18 | -10.122 | 5.91 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -13.868 | 2.45 | air | asphere |
| 20 | -9.722 | 7.6 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -7.658 | 3.02 | air | asphere |
| 22 | -16.164 | 3.7 | 1.63490 / 23.88 | element 12, asphere |
| 23 | -27.524 | 0.05 | air | asphere |
| 24 | 7.572 | 5.94 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 3.912 | 6 | air | asphere |
| 26 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 6.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.58 | -9.12075E-04 | 5.36263E-05 | -3.61636E-06 | 0 |
| 2 | 0.348 | -6.71325E-04 | 4.96564E-06 | -1.02244E-07 | 0 |
| 3 | -0.448 | 2.69179E-05 | 2.59561E-07 | 1.81093E-09 | 0 |
| 4 | -2.729 | 2.62358E-05 | 1.66698E-06 | -5.24204E-09 | 0 |
| 5 | -2409.52 | -5.88015E-06 | -5.65544E-08 | 0 | 0 |
| 6 | 0.023 | 8.78714E-06 | 4.93409E-09 | 0 | 0 |
| 7 | -2.423 | -3.77237E-05 | -3.90286E-07 | 6.14283E-09 | 0 |
| 8 | 1.443 | -3.05033E-05 | 1.086E-07 | 1.41866E-09 | 0 |
| 16 | -1.658 | -1.51099E-05 | 1.28932E-07 | -7.26513E-10 | 0 |
| 17 | 0.184 | -2.4395E-05 | -7.20933E-08 | 4.75546E-10 | 0 |
| 18 | 0.132 | 6.92244E-06 | 6.19572E-07 | 8.38466E-09 | 0 |
| 19 | -2.887 | 8.20744E-06 | -4.23855E-07 | 2.8003E-09 | 0 |
| 20 | -0.631 | -4.16331E-06 | -1.26465E-07 | -9.14719E-09 | 0 |
| 21 | -1.191 | 5.22955E-05 | -4.06789E-07 | -1.05876E-09 | 0 |
| 22 | -31.151 | 7.85252E-05 | -4.81367E-07 | -3.45006E-09 | 2.89579E-12 |
| 23 | -0.713 | -4.71492E-05 | -4.75038E-08 | -1.74975E-10 | -7.9736E-12 |
| 24 | -4.264 | -3.18002E-04 | 1.39934E-06 | 7.25578E-09 | -5.39754E-11 |
| 25 | -1.881 | -3.56331E-04 | 5.70132E-06 | -5.32334E-08 | 2.10863E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.96 | mm | 0.0358 | printed | TABLE-US-00061 or the text next to it |
| m | magnification |  | -3.57 |  | 0.014 | printed | TABLE-US-00061 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 8.22, 2.41 and 0.86 micrometers.
