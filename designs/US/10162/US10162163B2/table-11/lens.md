# Reproduction lens for a close object, 15 elements, 40.83 mm, magnification 0.33, NA 0.08

- lens: US10162163B2/table-11
- source: US10162163B2
- example: TABLE-US-00011 in text.md
- type: reproduction lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 40.83
- numerical_aperture: 0.08
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 15 elements and 10 aspheric
surfaces. The focal length is 40.83 mm, the magnification -0.33 and the numerical aperture on the
side of the object 0.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.0328 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.08.
- Field: object heights up to 25.1818.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1300.000 | 7.57 | 1.74400 / 44.78 | element 1 |
| 2 | -92.940 | 8.95 | air |  |
| 3 | 450.433 | 6.9 | 1.74400 / 44.78 | element 2 |
| 4 | -100.000 | 29.57 | air |  |
| 5 | 30.062 | 1.5 | 1.65844 / 50.88 | element 3 |
| 6 | 19.983 | 4.85 | air |  |
| 7 | -17.168 | 1.54 | 1.68893 / 31.08 | element 4, asphere |
| 8 | 29.120 | 3.97 | air | asphere |
| 9 | 138.714 | 4.77 | 1.49700 / 81.61 | element 5 |
| 10 | -17.755 | 0.3 | air |  |
| 11 | 688.712 | 4.3 | 1.84666 / 23.78 | element 6 |
| 12 | -18.404 | 1.65 | 1.72047 / 34.71 | element 7 |
| 13 | 49.667 | 1.16 | air |  |
| 14 | infinity | -0.88 | air | stop |
| 15 | 20.588 | 4.47 | 1.53366 / 55.96 | element 8, asphere |
| 16 | -51.733 | 0.3 | air | asphere |
| 17 | -130.239 | 1.5 | 1.72047 / 34.71 | element 9 |
| 18 | 17.267 | 6.23 | 1.61800 / 63.33 | element 10 |
| 19 | -27.784 | 0.1 | air |  |
| 20 | infinity | 21 | 1.84666 / 23.78 | element 11 |
| 21 | infinity | 0.1 | air |  |
| 22 | 18.930 | 6.15 | 1.49700 / 81.61 | element 12, asphere |
| 23 | -30.795 | 0.3 | air | asphere |
| 24 | 37.509 | 2.51 | 1.70154 / 41.24 | element 13 |
| 25 | 10.194 | 4.61 | air |  |
| 26 | 65.474 | 4.47 | 1.53366 / 55.96 | element 14, asphere |
| 27 | -15.000 | 1.61 | air | asphere |
| 28 | -14.191 | 1.5 | 1.53366 / 55.96 | element 15, asphere |
| 29 | 26.505 | 3 | air | asphere |
| 30 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 31 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -1 | -3.03636E-05 | 2.24632E-07 |
| 8 | -6.356 | 3.47543E-05 | 0 |
| 15 | 0 | -5.567E-06 | 0 |
| 16 | 0.794 | 3.35442E-05 | 0 |
| 22 | 0 | 6.04102E-06 | 0 |
| 23 | 0 | 6.35238E-05 | 0 |
| 26 | 0 | -1.76668E-04 | 0 |
| 27 | 0 | 4.88289E-05 | 0 |
| 28 | 0 | 1.83935E-04 | 0 |
| 29 | 0 | -2.64475E-04 | -3.11887E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.83 | mm | 0.163 | printed | TABLE-US-00011 or the text next to it |
| m | magnification |  | -0.33 |  | 0.0013 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 116.9 | mm | 0.701 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | 23.3 | mm | 0.14 | printed | TABLE-US-00024 |
| f_element15 | focal length of element 15 in air |  | -17.1 | mm | 0.103 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 3.53, 0.11 and 0.15
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 30 mm, object height 25.2
  mm, diameter of the stop 14.9 mm, greatest angle of a central ray at the image 12.6 degrees. This
  file gives 30.03, 25.18, 15.77 (filled by the rays at the printed numerical aperture) and 12.2.
