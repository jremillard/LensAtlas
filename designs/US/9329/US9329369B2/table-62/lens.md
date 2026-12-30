# Microscope objective for a close object, 13 elements, 8.92 mm, magnification 3.56, NA 0.6

- lens: US9329369B2/table-62
- source: US9329369B2
- example: TABLE-US-00062 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.92
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 8.92 mm, the magnification
-3.56 and the numerical aperture on the side of the object 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.634 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.6.
- Field: object heights up to 2.2275.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.518 | 6.48 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -38.017 | 0.07 | air | asphere |
| 3 | 23.626 | 5.62 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -13.766 | 0.05 | air | asphere |
| 5 | 474.790 | 0.49 | 1.58364 / 30.30 | element 3, asphere |
| 6 | 31.840 | 0.05 | air | asphere |
| 7 | 9.994 | 6.43 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -22.550 | 0.06 | air | asphere |
| 9 | 37.796 | 4.55 | 1.61800 / 63.33 | element 5 |
| 10 | -9.723 | 0.5 | 1.72047 / 34.71 | element 6 |
| 11 | 15.791 | 1.51 | air |  |
| 12 | infinity | 0.83 | air | stop |
| 13 | -23.405 | 0.5 | 1.72047 / 34.71 | element 7 |
| 14 | 18.836 | 3.04 | 1.61800 / 63.33 | element 8 |
| 15 | -24.432 | 0.05 | air |  |
| 16 | 13.826 | 5.68 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -20.280 | 9.47 | air | asphere |
| 18 | -10.093 | 5.91 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -13.913 | 3.08 | air | asphere |
| 20 | -9.681 | 7.68 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -7.639 | 3.02 | air | asphere |
| 22 | -16.165 | 3.77 | 1.63490 / 23.88 | element 12, asphere |
| 23 | -27.283 | 0.05 | air | asphere |
| 24 | 7.584 | 5.93 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 3.906 | 6 | air | asphere |
| 26 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 5.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.475 | -8.84441E-04 | 6.04064E-05 | -5.76698E-06 | 0 |
| 2 | -0.958 | -6.68132E-04 | 5.04103E-06 | -1.03257E-07 | 0 |
| 3 | -0.479 | 2.66301E-05 | 2.47046E-07 | 1.70474E-09 | 0 |
| 4 | -2.726 | 2.6264E-05 | 1.67016E-06 | -5.41971E-09 | 0 |
| 5 | -2345.875 | -5.83422E-06 | -4.85118E-08 | 0 | 0 |
| 6 | -0.006 | 8.68836E-06 | -4.70192E-09 | 0 | 0 |
| 7 | -2.425 | -3.77595E-05 | -3.84874E-07 | 5.86446E-09 | 0 |
| 8 | 1.45 | -3.05845E-05 | 1.01828E-07 | 1.5299E-09 | 0 |
| 16 | -1.658 | -1.51124E-05 | 1.26975E-07 | -7.28488E-10 | 0 |
| 17 | 0.179 | -2.42938E-05 | -6.94876E-08 | 3.98116E-10 | 0 |
| 18 | 0.132 | 7.07169E-06 | 6.32887E-07 | 9.67925E-09 | 0 |
| 19 | -2.89 | 8.40985E-06 | -4.16581E-07 | 2.92048E-09 | 0 |
| 20 | -0.632 | -3.89651E-06 | -1.34905E-07 | -9.44213E-09 | 0 |
| 21 | -1.191 | 5.24213E-05 | -4.02486E-07 | -1.05494E-09 | 0 |
| 22 | -30.784 | 7.94179E-05 | -4.73842E-07 | -3.45074E-09 | 2.8053E-12 |
| 23 | -0.621 | -4.7744E-05 | -4.56224E-08 | -8.13918E-11 | -7.89572E-12 |
| 24 | -4.243 | -3.18831E-04 | 1.39907E-06 | 7.38731E-09 | -5.05176E-11 |
| 25 | -1.87 | -3.34225E-04 | 5.68135E-06 | -5.42846E-08 | 2.31442E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.92 | mm | 0.0357 | printed | TABLE-US-00062 or the text next to it |
| m | magnification |  | -3.56 |  | 0.014 | printed | TABLE-US-00062 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -22.27 | mm | 0.134 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 14.55 | mm | 0.0873 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | -58.5 | mm | 0.351 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 14.91 | mm | 0.0895 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 12.99 | mm | 0.0779 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -8.28 | mm | 0.0497 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -14.41 | mm | 0.0865 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 17.68 | mm | 0.106 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 17.51 | mm | 0.105 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -146.4 | mm | 0.878 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 26.02 | mm | 0.156 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -71.96 | mm | 0.432 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -34.37 | mm | 0.206 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.24, 1.52 and 0.56
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 1.64 mm, object height 2.2
  mm, diameter of the stop 11.92 mm, greatest angle of a central ray at the image 12.41 degrees.
  This file gives 1.63, 2.23, 11.83 (filled by the rays at the printed numerical aperture) and 12.4.
