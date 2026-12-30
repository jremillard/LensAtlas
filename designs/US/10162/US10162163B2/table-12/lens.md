# Reproduction lens for a close object, 15 elements, 44.61 mm, magnification 0.32, NA 0.07

- lens: US10162163B2/table-12
- source: US10162163B2
- example: TABLE-US-00012 in text.md
- type: reproduction lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.61
- numerical_aperture: 0.07
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 15 elements and 10 aspheric
surfaces. The focal length is 44.61 mm, the magnification -0.32 and the numerical aperture on the
side of the object 0.07.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 49.9348 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.07.
- Field: object heights up to 25.2188.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1300.000 | 7.1 | 1.74400 / 44.78 | element 1 |
| 2 | -105.419 | 0.3 | air |  |
| 3 | 140.388 | 7.39 | 1.74400 / 44.78 | element 2 |
| 4 | -194.275 | 30.91 | air |  |
| 5 | 30.039 | 4.14 | 1.65844 / 50.88 | element 3 |
| 6 | 28.128 | 4.56 | air |  |
| 7 | -15.258 | 1.5 | 1.68893 / 31.08 | element 4, asphere |
| 8 | 18.328 | 3.61 | air | asphere |
| 9 | 31.151 | 5.16 | 1.49700 / 81.61 | element 5 |
| 10 | -21.226 | 1.47 | air |  |
| 11 | -145.250 | 4.18 | 1.84666 / 23.78 | element 6 |
| 12 | -16.098 | 1.5 | 1.72047 / 34.71 | element 7 |
| 13 | 80.466 | 0.92 | air |  |
| 14 | infinity | -0.82 | air | stop |
| 15 | 18.401 | 4.16 | 1.53366 / 55.96 | element 8, asphere |
| 16 | -87.438 | 0.3 | air | asphere |
| 17 | -154.898 | 1.5 | 1.72047 / 34.71 | element 9 |
| 18 | 16.958 | 5.83 | 1.61800 / 63.33 | element 10 |
| 19 | -27.784 | 0.1 | air |  |
| 20 | infinity | 21 | 1.84666 / 23.78 | element 11 |
| 21 | infinity | 0.1 | air |  |
| 22 | 23.425 | 4.91 | 1.49700 / 81.61 | element 12, asphere |
| 23 | -57.533 | 0.31 | air | asphere |
| 24 | 17.089 | 2.69 | 1.70154 / 41.24 | element 13 |
| 25 | 9.610 | 5.1 | air |  |
| 26 | 114.912 | 4.56 | 1.53366 / 55.96 | element 14, asphere |
| 27 | -15.000 | 0.61 | air | asphere |
| 28 | -14.365 | 1.5 | 1.53366 / 55.96 | element 15, asphere |
| 29 | 30.245 | 3 | air | asphere |
| 30 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 31 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -1 | 6.26501E-05 | -5.3585E-08 |
| 8 | -2.84 | 7.35168E-05 | 0 |
| 15 | 0 | -2.09235E-05 | 0 |
| 16 | -86.4 | 2.94789E-05 | 0 |
| 22 | 0 | 4.47741E-05 | 0 |
| 23 | 0 | 7.95877E-05 | 0 |
| 26 | 0 | -1.25123E-04 | 0 |
| 27 | 0 | -1.31313E-05 | 0 |
| 28 | 0 | 2.51968E-05 | 0 |
| 29 | 0 | -2.66681E-04 | -4.98113E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.61 | mm | 0.178 | printed | TABLE-US-00012 or the text next to it |
| m | magnification |  | -0.32 |  | 0.0013 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 131.3 | mm | 0.788 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | 25.2 | mm | 0.151 | printed | TABLE-US-00024 |
| f_element15 | focal length of element 15 in air |  | -18 | mm | 0.108 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.62, 0.24 and 0.24
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 50 mm, object height 25.2
  mm, diameter of the stop 14.4 mm, greatest angle of a central ray at the image 12.2 degrees. This
  file gives 49.93, 25.22, 13.73 (filled by the rays at the printed numerical aperture) and 11.7.
