# Microscope objective for a close object, 11 elements, 2.8 mm, magnification 4.18, NA 0.74

- lens: US9151937B2/table-87
- source: US9151937B2
- example: TABLE-US-00087 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.8
- numerical_aperture: 0.74
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 2.8 mm, the magnification
-4.18 and the numerical aperture on the side of the object 0.74.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.6482 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.74.
- Field: object heights up to 0.5335.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.798 | 1.9 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -6.396 | 0.05 | air | asphere |
| 3 | 7.086 | 2.06 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -9.324 | 0.18 | air | asphere |
| 5 | 3.430 | 2.38 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -13.065 | 0.06 | air | asphere |
| 7 | -11.385 | 1.9 | 1.61800 / 63.33 | element 4 |
| 8 | -3.594 | 0.5 | 1.72047 / 34.71 | element 5 |
| 9 | 16.094 | 0.33 | air |  |
| 10 | infinity | 0.33 | air | stop |
| 11 | -16.057 | 0.5 | 1.72047 / 34.71 | element 6 |
| 12 | 5.835 | 2.86 | 1.61800 / 63.33 | element 7 |
| 13 | -8.690 | 0.05 | air |  |
| 14 | 6.232 | 4.02 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -9.315 | 3.51 | air | asphere |
| 16 | -4.074 | 3.92 | 1.58364 / 30.30 | element 9, asphere |
| 17 | -8.282 | 2.17 | air | asphere |
| 18 | -13.370 | 2.21 | 1.63490 / 23.88 | element 10, asphere |
| 19 | -7.760 | 1.21 | air | asphere |
| 20 | 3.535 | 3.61 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 1.476 | 4 | air | asphere |
| 22 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 1.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.655 | -2.80796E-04 | -9.6391E-03 | 4.92454E-03 | 0 |
| 2 | 5.942 | -1.18699E-02 | 7.12983E-04 | -1.53686E-04 | 0 |
| 3 | -0.447 | -1.97368E-04 | 6.28902E-05 | -7.46102E-07 | 0 |
| 4 | -16.463 | 4.48373E-04 | 1.18444E-04 | -4.32048E-06 | 0 |
| 5 | -2.743 | -6.97098E-04 | -3.36286E-05 | 2.94162E-07 | 0 |
| 6 | 9.641 | -8.56705E-04 | -1.66634E-05 | 4.35943E-06 | 0 |
| 14 | -0.885 | -8.82094E-04 | -1.12042E-05 | 6.24152E-07 | 0 |
| 15 | -0.269 | 1.80079E-04 | -4.28347E-05 | 9.77123E-07 | 0 |
| 16 | -0.713 | 4.31675E-03 | -2.71566E-04 | 3.38626E-06 | 0 |
| 17 | -0.493 | 3.6075E-03 | -1.95719E-04 | 2.2281E-06 | 0 |
| 18 | -78.87 | 1.0892E-03 | -2.97701E-04 | 1.06145E-05 | -4.47403E-07 |
| 19 | -0.052 | -7.53657E-04 | -8.77181E-07 | -1.92215E-06 | 1.95988E-08 |
| 20 | -2.024 | -4.21997E-03 | 1.26487E-04 | 1.39491E-05 | -4.19985E-07 |
| 21 | -0.889 | -2.88436E-02 | 3.04215E-03 | -2.40665E-04 | 2.08658E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.0112 | printed | TABLE-US-00087 or the text next to it |
| m | magnification |  | -4.18 |  | 0.017 | printed | TABLE-US-00087 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23.5 | mm | 0.141 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 6.67 | mm | 0.04 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 5.74 | mm | 0.0344 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 7.78 | mm | 0.0467 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -4.03 | mm | 0.0242 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -5.88 | mm | 0.0353 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 6.11 | mm | 0.0367 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 8.22 | mm | 0.0493 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | -20.92 | mm | 0.126 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 25.26 | mm | 0.152 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -12.2 | mm | 0.0732 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 23.55, 7.32 and 1.76
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 0.65 mm, object height 0.5
  mm, diameter of the stop 5.92 mm, greatest angle of a central ray at the image 10.98 degrees. This
  file gives 0.65, 0.53, 5.91 (filled by the rays at the printed numerical aperture) and 11.0.
