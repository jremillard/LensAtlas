# Infrared lens, 4 elements, 3.86 mm, f/1.45

- lens: US10908391B2/embodiment-10
- source: US10908391B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.86
- f_number: 1.45
- half_field_deg: 35.4
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.86 mm at f/1.45, with a half field of 35.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.821 | 0.999 | 1.641 / 19.4 | element 1, asphere |
| 2 | 4.577 | 0.217 | air | asphere |
| 3 | infinity | 0.5 | air | stop |
| 4 | -2.683 | 0.249 | 1.641 / 19.4 | element 2, asphere |
| 5 | -15.87 | -0.096 | air | asphere |
| 6 | infinity | 0.189 | air |  |
| 7 | 5.06 | 0.92 | 1.641 / 19.4 | element 3, asphere |
| 8 | -5.648 | 0.539 | air | asphere |
| 9 | 1.496 | 0.454 | 1.594 / 26 | element 4, asphere |
| 10 | 1.106 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.508 / 64.2 |  |
| 12 | infinity | 0.312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.3356 | 3.5002E-02 | 5.5809E-02 | -1.1341E-01 | 1.3085E-01 | -8.2989E-02 | 2.7706E-02 | -3.7744E-03 |
| 2 | -97.723 | 1.1847E-01 | -1.7396E-01 | 2.4796E-01 | -2.6801E-01 | 1.9223E-01 | -8.0202E-02 | 1.4114E-02 |
| 4 | 3.2723 | -1.9435E-01 | 6.7665E-01 | -1.5539E+00 | 2.2895E+00 | -1.9304E+00 | 8.6694E-01 | -1.6308E-01 |
| 5 | 88.509 | -4.982E-01 | 1.121E+00 | -1.7258E+00 | 1.747E+00 | -9.9322E-01 | 2.7836E-01 | -2.6841E-02 |
| 7 | -4.2452 | -3.5407E-01 | 3.4634E-01 | 3.2188E-01 | -1.9704E+00 | 3.4515E+00 | -3.2514E+00 | 1.7699E+00 |
| 8 | -20.578 | -2.0389E-01 | 2.4154E-01 | -3.4543E-01 | 3.9536E-01 | -3.1475E-01 | 1.637E-01 | -5.1464E-02 |
| 9 | -6.335 | -2.783E-01 | 6.158E-02 | 4.8413E-03 | 4.0584E-03 | -4.8187E-03 | 1.5407E-03 | -2.3829E-04 |
| 10 | -2.2912 | -3.131E-01 | 2.0928E-01 | -1.1135E-01 | 4.213E-02 | -1.0555E-02 | 1.6821E-03 | -1.6069E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | -5.2621E-01 | 6.6283E-02 |
| 8 | 8.7471E-03 | -6.1424E-04 |
| 9 | 1.8532E-05 | -5.8257E-07 |
| 10 | 8.1627E-06 | -1.621E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.13 | mm | 0.033 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.07 | mm | 0.0406 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.31 | mm | 0.0345 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.6 | mm | 0.101 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
