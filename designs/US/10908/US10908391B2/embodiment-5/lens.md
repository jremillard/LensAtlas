# Infrared lens, 4 elements, 1.86 mm, f/1.1

- lens: US10908391B2/embodiment-5
- source: US10908391B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.86
- f_number: 1.1
- half_field_deg: 39
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 1.86 mm at f/1.1, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.227 | 0.368 | 1.617 / 23.5 | element 1, asphere |
| 2 | 1.258 | 0.151 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | 1.298 | 0.321 | 1.617 / 23.5 | element 2, asphere |
| 5 | 2.55 | 0.266 | air | asphere |
| 6 | -2.831 | 0.515 | 1.617 / 23.5 | element 3, asphere |
| 7 | -1.049 | 0.03 | air | asphere |
| 8 | 1.071 | 0.28 | 1.617 / 23.5 | element 4, asphere |
| 9 | 0.834 | 0.46 | air | asphere |
| 10 | infinity | 0.21 | 1.508 / 64.2 |  |
| 11 | infinity | 0.333 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.0403 | -3.6649E-03 | -1.5499E-01 | 9.0091E-01 | -2.0181E+00 | 2.0893E+00 | -8.9426E-01 | 0 |
| 2 | 0.3744 | -3.9389E-01 | 4.6841E-01 | -2.115E+00 | 4.1062E+00 | -4.3635E+00 | 1.8396E+00 | 0 |
| 4 | 0.29706 | 2.9577E-02 | -2.0744E+00 | 7.7134E+00 | -2.0828E+01 | 2.4197E+01 | -1.0191E+01 | 0 |
| 5 | -25.993 | 4.1315E-01 | -3.8351E-01 | -1.1675E+00 | 1.0605E+00 | 1.2092E-02 | -2.0403E-01 | 0 |
| 6 | -13.044 | 2.6756E-01 | -1.0456E+00 | 4.2181E+00 | -6.1258E+00 | 2.6884E+00 | 1.451E+00 | -1.2383E+00 |
| 7 | -1.6184 | -2.7542E-01 | 1.2985E+00 | -2.1939E+00 | -3.8297E-01 | 7.6113E+00 | -8.8737E+00 | 3.0415E+00 |
| 8 | -1.0104 | -9.9288E-01 | 2.3112E+00 | -5.197E+00 | 7.5791E+00 | -6.5088E+00 | 2.9422E+00 | -5.328E-01 |
| 9 | -2.0528 | -6.2203E-01 | 9.4791E-01 | -1.2633E+00 | 1.1692E+00 | -6.7958E-01 | 2.1136E-01 | -2.6031E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.86 | mm | 0.00744 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.64 | mm | 0.117 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.43 | mm | 0.0194 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.13 | mm | 0.089 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
