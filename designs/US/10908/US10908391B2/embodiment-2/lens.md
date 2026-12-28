# Infrared lens, 4 elements, 2.02 mm, f/1.25

- lens: US10908391B2/embodiment-2
- source: US10908391B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 2.02
- f_number: 1.25
- half_field_deg: 36.6
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.02 mm at f/1.25, with a half field of 36.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.277 | air | stop |
| 2 | 0.93 | 0.174 | 1.961 / 20.7 | element 1, asphere |
| 3 | 0.833 | 0.232 | air | asphere |
| 4 | 1.841 | 0.664 | 1.649 / 18.4 | element 2, asphere |
| 5 | -21.146 | 0.259 | air | asphere |
| 6 | -1.991 | 0.316 | 1.649 / 18.4 | element 3, asphere |
| 7 | -1.405 | 0.01 | air | asphere |
| 8 | 1.177 | 0.39 | 1.649 / 18.4 | element 4, asphere |
| 9 | 1.075 | 0.5 | air | asphere |
| 10 | infinity | 0.11 | 1.508 / 64.2 |  |
| 11 | infinity | 0.461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3716 | 5.7168E-02 | -4.2714E-01 | 1.2744E+00 | -2.6259E+00 | 2.3921E+00 | -9.4825E-01 | 0 |
| 3 | -4.0113 | 6.0659E-01 | -1.6125E+00 | 3.5274E+00 | -5.8936E+00 | 5.102E+00 | -1.74E+00 | 0 |
| 4 | 1.6536 | -1.3046E-01 | 7.004E-02 | -6.4117E-01 | 1.1731E+00 | -8.2688E-01 | 1.9932E-01 | 0 |
| 5 | 71.331 | -1.2019E-01 | -2.3587E-01 | -3.5215E-01 | 1.843E+00 | -2.1526E+00 | 8.2778E-01 | 0 |
| 6 | 1.0634 | 4.7753E-01 | -1.02E+00 | -7.3678E-01 | 8.4256E+00 | -1.4129E+01 | 9.932E+00 | -2.6671E+00 |
| 7 | -0.60298 | 3.8914E-01 | -1.798E+00 | 5.8336E+00 | -1.1188E+01 | 1.502E+01 | -1.1108E+01 | 3.1898E+00 |
| 8 | -0.66801 | -4.872E-01 | -2.0756E-01 | 1.2576E+00 | -2.3246E+00 | 2.4389E+00 | -1.4442E+00 | 3.5353E-01 |
| 9 | -8.194 | 2.4104E-01 | -1.1667E+00 | 2.0742E+00 | -2.2083E+00 | 1.401E+00 | -4.9069E-01 | 7.2583E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.02 | mm | 0.00808 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -65.7 | mm | 0.526 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.06 | mm | 0.0485 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 37.44 | mm | 0.3 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element1` (calculated -68.7223): printed -65.70, table gives -68.72; weak
  meniscus element, very sensitive to the rounding of radii and index.
- **Doubtful value** `f_element4` (calculated 37.861): printed 37.44, table gives 37.86; weak
  meniscus element, sensitive to the rounding of radii and index.
