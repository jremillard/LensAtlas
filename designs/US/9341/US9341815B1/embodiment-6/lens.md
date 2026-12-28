# Infrared lens, 3 elements, 2.36 mm, f/2.4

- lens: US9341815B1/embodiment-6
- source: US9341815B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.36
- f_number: 2.4
- half_field_deg: 28.8
- wavelength_um: 0.81
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.36 mm at f/2.4, with a half field of 28.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.81 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.276 | 0.8 | 1.528 / 55.7 | element 1, asphere |
| 2 | -7.535 | 0.064 | air | asphere |
| 3 | infinity | 0.345 | air | stop |
| 4 | -1.1 | 0.532 | 1.57 / 30.2 | element 2, asphere |
| 5 | -0.52 | 0.035 | air | asphere |
| 6 | 100 | 0.3 | 1.57 / 30.2 | element 3, asphere |
| 7 | 0.634 | 0.4 | air | asphere |
| 8 | infinity | 0.21 | 1.511 / 64.2 |  |
| 9 | infinity | 0.331 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2736 | -6.0697E-02 | -2.937E-02 | 1.1158E-02 | -3.1127E-01 | 1.6998E-01 | 0 | 0 |
| 2 | -30.888 | -1.6673E-01 | -4.2436E-01 | 4.4085E+00 | -1.8216E+01 | 2.5523E+01 | 0 | 0 |
| 4 | -16.143 | -1.5035E+00 | -1.1983E+00 | 8.8482E+01 | -9.2533E+02 | 4.2192E+03 | -6.8951E+03 | 0 |
| 5 | -3.543 | -2.6114E+00 | 1.5854E+01 | -6.0385E+01 | 1.1103E+02 | -6.1956E+01 | -8.1954E+00 | 0 |
| 6 | -90 | -4.2127E+00 | 2.7669E+01 | -1.2553E+02 | 3.5714E+02 | -6.2695E+02 | 6.3024E+02 | -2.7181E+02 |
| 7 | -9.5265 | -1.2889E+00 | 4.3185E+00 | -1.1116E+01 | 1.8305E+01 | -1.8515E+01 | 1.0379E+01 | -2.4318E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.36 | mm | 0.00944 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.12 | mm | 0.00896 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
