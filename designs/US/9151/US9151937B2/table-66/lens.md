# Microscope objective for a close object, 13 elements, 5.82 mm, magnification 3.56, NA 0.6

- lens: US9151937B2/table-66
- source: US9151937B2
- example: TABLE-US-00066 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.82
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 5.82 mm, the magnification
-3.56 and the numerical aperture on the side of the object 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.4791 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.6.
- Field: object heights up to 1.4691.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.744 | 4.55 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -28.324 | 0.05 | air | asphere |
| 3 | 17.647 | 4.11 | 1.63490 / 23.88 | element 2, asphere |
| 4 | -10.252 | 0.05 | air | asphere |
| 5 | 368.125 | 0.7 | 1.58364 / 30.30 | element 3, asphere |
| 6 | 23.485 | 0.05 | air | asphere |
| 7 | 7.303 | 3.75 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -16.608 | 0.05 | air | asphere |
| 9 | 27.992 | 3.48 | 1.61800 / 63.33 | element 5 |
| 10 | -7.240 | 0.5 | 1.72047 / 34.71 | element 6 |
| 11 | 11.712 | 0.93 | air |  |
| 12 | infinity | 0.68 | air | stop |
| 13 | -16.247 | 0.5 | 1.72047 / 34.71 | element 7 |
| 14 | 14.941 | 2.48 | 1.61800 / 63.33 | element 8 |
| 15 | -17.172 | 0.05 | air |  |
| 16 | 10.250 | 5.04 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -14.686 | 7.09 | air | asphere |
| 18 | -7.433 | 3.4 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -10.047 | 2.59 | air | asphere |
| 20 | -6.674 | 5.39 | 1.61421 / 25.60 | element 11, asphere |
| 21 | -5.707 | 2.1 | air | asphere |
| 22 | -11.710 | 2.68 | 1.63490 / 23.88 | element 12, asphere |
| 23 | -20.113 | 0.08 | air | asphere |
| 24 | 5.560 | 4.27 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 2.881 | 4.5 | air | asphere |
| 26 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 2.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.466 | -1.83113E-03 | 2.20399E-04 | -4.01986E-05 | 0 |
| 2 | -4.154 | -1.67302E-03 | 2.41417E-05 | -9.14504E-07 | 0 |
| 3 | -0.713 | 6.22862E-05 | 1.21873E-06 | 2.05895E-08 | 0 |
| 4 | -2.747 | 6.5496E-05 | 7.63953E-06 | -3.72649E-08 | 0 |
| 5 | -2888.742 | -1.51322E-05 | -1.13362E-07 | 0 | 0 |
| 6 | -0.115 | 2.12292E-05 | -4.40257E-08 | 0 | 0 |
| 7 | -2.422 | -9.18841E-05 | -1.6965E-06 | 4.50496E-08 | 0 |
| 8 | 1.359 | -7.73141E-05 | 3.20836E-07 | 1.45375E-08 | 0 |
| 16 | -1.661 | -3.80858E-05 | 6.00548E-07 | -3.31015E-09 | 0 |
| 17 | 0.087 | -6.24513E-05 | -2.33471E-07 | 7.81939E-09 | 0 |
| 18 | 0.116 | 6.47632E-06 | 1.93794E-06 | 8.7543E-08 | 0 |
| 19 | -2.967 | 3.57609E-05 | -1.49735E-06 | 2.83588E-08 | 0 |
| 20 | -0.611 | -1.58294E-05 | -1.07032E-06 | -9.97644E-08 | 0 |
| 21 | -1.189 | 1.2867E-04 | -1.99874E-06 | -1.23533E-08 | 0 |
| 22 | -30.969 | 2.14284E-04 | -2.50014E-06 | -3.94482E-08 | 1.75181E-11 |
| 23 | 0.274 | -1.40593E-04 | -2.34596E-07 | -2.72736E-09 | -1.34264E-10 |
| 24 | -4.46 | -8.31533E-04 | 6.06058E-06 | 7.30319E-08 | -5.38583E-10 |
| 25 | -1.87 | -7.81641E-04 | 2.80809E-05 | -5.72873E-07 | 6.4307E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.82 | mm | 0.0233 | printed | TABLE-US-00066 or the text next to it |
| m | magnification |  | -3.56 |  | 0.014 | printed | TABLE-US-00066 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.9 | mm | 0.107 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 10.83 | mm | 0.065 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | -43.01 | mm | 0.258 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 10.77 | mm | 0.0646 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 9.67 | mm | 0.058 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -6.14 | mm | 0.0368 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -10.73 | mm | 0.0644 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 13.32 | mm | 0.0799 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 13.02 | mm | 0.0781 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -94 | mm | 0.564 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 20.56 | mm | 0.123 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -50.37 | mm | 0.302 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -25.11 | mm | 0.151 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 4.03, 2.13 and 1.16
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 1.49 mm, object height 1.5
  mm, diameter of the stop 8.89 mm, greatest angle of a central ray at the image 13.18 degrees. This
  file gives 1.48, 1.47, 8.82 (filled by the rays at the printed numerical aperture) and 13.2.
