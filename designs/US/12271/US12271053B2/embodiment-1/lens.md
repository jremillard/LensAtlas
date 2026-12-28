# Infrared lens, 4 elements, 4.86 mm, f/1.89

- lens: US12271053B2/embodiment-1
- source: US12271053B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.86
- f_number: 1.89
- half_field_deg: 32.2
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical system,
image capturing unit and electronic device". It has 4 elements and 4 aspheric surfaces. The focal
length is 4.86 mm at f/1.89, with a half field of 32.2 degrees.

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
- Half field: 32.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.6058 | 0.7 | 1.508 / 64.2 | element 1 |
| 2 | 2.3808 | 0.902 | air |  |
| 3 | 2.6079 | 2.324 | 1.787 / 46.6 | element 2 |
| 4 | 89.2857 | 0.103 | air |  |
| 5 | infinity | 0.735 | air | stop |
| 6 | -4.18 | 1.9 | 1.641 / 19.5 | element 3, asphere |
| 7 | -1.9761 | 0.05 | air | asphere |
| 8 | 2.6145 | 0.43 | 1.594 / 25.6 | element 4, asphere |
| 9 | 1.5272 | 1 | air | asphere |
| 10 | infinity | 0.7 | 1.508 / 64.2 |  |
| 11 | infinity | 1.835 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 3.70927 | -3.03515912E-04 | -7.70774452E-02 | 1.66351892E-01 | -2.19156498E-01 | 1.57740996E-01 | -5.89056183E-02 | 8.70102697E-03 |
| 7 | -3.84371 | -2.49188249E-02 | 1.13036945E-02 | -7.9078135E-03 | 2.79027516E-03 | -4.29043639E-04 | 1.65835761E-07 | 4.79718011E-06 |
| 8 | -15.6867 | -2.1376164E-02 | 2.14441419E-02 | -1.37983899E-02 | 5.26535084E-03 | -1.15845137E-03 | 1.35115999E-04 | -6.39813441E-06 |
| 9 | -5.46819 | -3.26434593E-02 | 2.51554262E-02 | -1.31314362E-02 | 4.32691142E-03 | -8.50580115E-04 | 9.02012967E-05 | -3.91671513E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.86 | mm | 0.0194 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.27 | mm | 0.0422 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.37 | mm | 0.035 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.25 | mm | 0.058 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  wavelength.
