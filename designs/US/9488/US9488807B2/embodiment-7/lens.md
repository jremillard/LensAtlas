# Infrared lens, 5 elements, 4.96 mm, f/1.6

- lens: US9488807B2/embodiment-7
- source: US9488807B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.96
- f_number: 1.6
- half_field_deg: 31.3
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.96 mm at f/1.6, with a half field of 31.3 degrees.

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
- Half field: 31.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.772 | 1.683 | 1.537 / 55.9 | element 1, asphere |
| 2 | 7.838 | 0.07 | air | asphere |
| 3 | infinity | 0.387 | air | stop |
| 4 | 2.145 | 0.42 | 1.62 / 23.5 | element 2, asphere |
| 5 | 2.027 | 0.442 | air | asphere |
| 6 | 16.391 | 0.609 | 1.527 / 55.7 | element 3, asphere |
| 7 | 12.911 | 0.221 | air | asphere |
| 8 | 4.403 | 1.093 | 1.527 / 55.7 | element 4, asphere |
| 9 | -3.207 | 0.337 | air | asphere |
| 10 | -9.364 | 0.35 | 1.527 / 55.7 | element 5, asphere |
| 11 | 1.963 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.51 / 64.2 |  |
| 13 | infinity | 0.164 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.1498 | 1.5728E-02 | -2.1945E-03 | 4.4014E-04 | -8.196E-05 | -8.1626E-06 | 4.1609E-06 | -5.6404E-07 |
| 2 | -8.1059 | -1.8954E-02 | -2.0771E-02 | 5.4103E-02 | -6.5808E-02 | 4.3681E-02 | -1.5123E-02 | 2.1352E-03 |
| 4 | -4.2878 | -1.8859E-03 | -4.9856E-03 | -2.095E-02 | 1.6838E-02 | -5.6891E-03 | 6.0858E-04 | 6.5062E-05 |
| 5 | -3.6959 | 2.3201E-02 | -1.3212E-02 | -9.4716E-03 | 9.1437E-03 | -2.5769E-03 | 2.0708E-04 | 1.7128E-05 |
| 6 | -90 | -2.607E-02 | 2.1218E-02 | -1.4062E-02 | 9.4247E-03 | -4.8108E-03 | 1.4715E-03 | -1.7425E-04 |
| 7 | 10.454 | -6.8957E-02 | -1.3791E-02 | 2.2784E-02 | -1.9531E-02 | 1.1043E-02 | -3.4688E-03 | 4.5836E-04 |
| 8 | -79.485 | 8.7115E-02 | -1.4591E-01 | 1.2418E-01 | -7.9295E-02 | 3.1397E-02 | -6.8934E-03 | 6.3643E-04 |
| 9 | -14.725 | 8.7197E-02 | -3.6469E-02 | 5.8942E-03 | 2.9795E-04 | -2.864E-04 | 4.3633E-05 | -2.2468E-06 |
| 10 | -1 | -5.125E-03 | -4.1257E-02 | 3.0282E-02 | -9.5246E-03 | 1.5802E-03 | -1.3476E-04 | 4.6566E-06 |
| 11 | -0.54645 | -1.4261E-01 | 5.0095E-02 | -1.673E-02 | 4.0015E-03 | -6.3232E-04 | 5.6392E-05 | -2.0975E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.96 | mm | 0.0198 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.16 | mm | 0.0573 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 165.22 | mm | 1.32 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -122.72 | mm | 0.982 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.05 | mm | 0.0244 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
