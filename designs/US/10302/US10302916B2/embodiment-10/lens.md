# Infrared lens, 4 elements, 3.12 mm, f/1.45

- lens: US10302916B2/embodiment-10
- source: US10302916B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.12
- f_number: 1.45
- half_field_deg: 38
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.12 mm at f/1.45, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.292 | 0.58 | 1.647 / 19.5 | element 1, asphere |
| 2 | 10.549 | -0.057 | air | asphere |
| 3 | infinity | 0.554 | air | stop |
| 4 | 3.197 | 0.334 | 1.647 / 19.5 | element 2, asphere |
| 5 | 5.153 | 0.682 | air | asphere |
| 6 | -0.855 | 0.471 | 1.619 / 23.5 | element 3, asphere |
| 7 | -1.071 | -0.687 | air | asphere |
| 8 | infinity | 0.722 | air |  |
| 9 | 1.24 | 0.824 | 1.548 / 40.4 | element 4, asphere |
| 10 | 1.588 | 1 | air | asphere |
| 11 | infinity | 0.3 | 1.51 / 64.2 |  |
| 12 | infinity | 0.277 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.549 | 1.9563E-02 | -4.6717E-02 | 4.8715E-03 | 9.0434E-03 | -8.0448E-03 | 6.2082E-09 | 0 |
| 2 | -90 | -5.3387E-02 | -4.2089E-02 | 2.1515E-02 | -9.9953E-03 | 1.8719E-03 | 4.0106E-09 | 0 |
| 4 | -32.401 | 9.0776E-02 | -3.0451E-01 | 3.3248E-01 | -3.002E-01 | 1.3858E-01 | -2.3585E-02 | 0 |
| 5 | -90 | 1.064E-01 | -2.1031E-01 | 9.1593E-02 | 5.3401E-02 | -1.0949E-01 | 5.6274E-02 | -9.2999E-03 |
| 6 | -0.79085 | 4.7212E-01 | -7.2837E-01 | 6.7907E-01 | -3.2087E-01 | 8.5288E-02 | -1.0796E-02 | 2.4296E-04 |
| 7 | -0.59791 | 1.3608E-01 | -3.2491E-01 | 5.4837E-01 | -5.629E-01 | 3.3845E-01 | -1.006E-01 | 1.1527E-02 |
| 9 | -2.4228 | -1.2605E-01 | 8.7874E-02 | -3.4392E-02 | 5.7519E-03 | 2.6457E-04 | -2.2098E-04 | 2.0486E-05 |
| 10 | -0.80848 | -1.527E-01 | 6.8535E-02 | -2.639E-02 | 6.4325E-03 | -9.6005E-04 | 7.9065E-05 | -2.8733E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.12 | mm | 0.0125 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.17 | mm | 0.0574 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.2 | mm | 0.0976 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -40.94 | mm | 0.328 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.61 | mm | 0.0449 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
