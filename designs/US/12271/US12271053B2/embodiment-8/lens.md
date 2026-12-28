# Infrared lens, 4 elements, 2.2 mm, f/2

- lens: US12271053B2/embodiment-8
- source: US12271053B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 2
- half_field_deg: 75.6
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical system,
image capturing unit and electronic device". It has 4 elements and 4 aspheric surfaces. The focal
length is 2.2 mm at f/2, with a half field of 75.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.5954 | 0.58 | 1.787 / 46.6 | element 1 |
| 2 | 2.0216 | 2.728 | air |  |
| 3 | 2.9007 | 1.401 | 1.787 / 46.6 | element 2 |
| 4 | -7.9635 | -0.025 | air |  |
| 5 | infinity | 0.95 | air | stop |
| 6 | -1.7552 | 0.665 | 1.656 / 18.4 | element 3, asphere |
| 7 | -1.8451 | 0.05 | air | asphere |
| 8 | 26.9078 | 0.84 | 1.535 / 56 | element 4, asphere |
| 9 | -9.7549 | 1.6 | air | asphere |
| 10 | infinity | 0.7 | 1.508 / 64.2 |  |
| 11 | infinity | 0.761 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | -2.59856 | -7.63731212E-02 | 6.09989301E-02 | -4.54557226E-02 | 3.90851343E-02 | -1.98134777E-02 | 3.7810017E-03 |
| 7 | -6.6399 | -8.51766656E-02 | 8.71194723E-02 | -5.19451163E-02 | 2.33042651E-02 | -5.16090193E-03 | 3.70382691E-04 |
| 8 | 71.6119 | 2.58540331E-02 | -1.04011207E-02 | 1.15327143E-03 | 5.62397456E-04 | -1.23625709E-04 | 6.00818009E-06 |
| 9 | 19.9643 | -7.91180393E-03 | 2.32183972E-03 | 1.35155186E-03 | -9.73310465E-04 | 2.61052461E-04 | -1.84744197E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.95 | mm | 0.0236 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 28.43 | mm | 0.227 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.48 | mm | 0.108 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
