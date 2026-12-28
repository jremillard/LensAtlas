# Infrared lens, 4 elements, 3.26 mm, f/1.28

- lens: US10302916B2/embodiment-9
- source: US10302916B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.26
- f_number: 1.28
- half_field_deg: 34.6
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.26 mm at f/1.28, with a half field of 34.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.132 | air | stop |
| 2 | 3.065 | 0.929 | 1.548 / 40.4 | element 1, asphere |
| 3 | -6.693 | 0.085 | air | asphere |
| 4 | infinity | 0.494 | air |  |
| 5 | -3.262 | 0.29 | 1.615 / 23.8 | element 2, asphere |
| 6 | -4 | 0.405 | air | asphere |
| 7 | -0.941 | 0.453 | 1.647 / 19.5 | element 3, asphere |
| 8 | -1.222 | -0.435 | air | asphere |
| 9 | infinity | 0.535 | air |  |
| 10 | 1.407 | 0.912 | 1.647 / 19.5 | element 4, asphere |
| 11 | 1.711 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.51 / 64.2 |  |
| 13 | infinity | 0.198 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -13.018 | 4.3644E-02 | -3.2612E-02 | -1.5547E-02 | 2.134E-02 | -8.3554E-03 | 1.4504E-09 | 0 |
| 3 | 4.2729 | -1.7612E-02 | -4.0588E-02 | 2.6764E-02 | -1.0547E-02 | 1.1629E-03 | 3.0507E-10 | 0 |
| 5 | -4.1958 | 7.7581E-02 | -2.8055E-01 | 3.7566E-01 | -3.1834E-01 | 1.3723E-01 | -2.2849E-02 | 0 |
| 6 | -18.002 | 1.5602E-01 | -1.9696E-01 | 9.7083E-02 | 4.9543E-02 | -1.1049E-01 | 5.6059E-02 | -9.2753E-03 |
| 7 | -1.0708 | 5.3748E-01 | -7.1871E-01 | 6.3762E-01 | -3.1894E-01 | 8.7598E-02 | -1.0783E-02 | 1.644E-04 |
| 8 | -0.49083 | 1.8909E-01 | -3.3642E-01 | 5.4769E-01 | -5.5738E-01 | 3.3596E-01 | -1.0072E-01 | 1.1588E-02 |
| 10 | -1.7259 | -1.4341E-01 | 8.305E-02 | -3.4002E-02 | 7.2786E-03 | -1.4967E-04 | -2.0217E-04 | 2.29E-05 |
| 11 | -1.4714 | -1.1378E-01 | 5.3162E-02 | -2.2957E-02 | 6.3752E-03 | -9.6665E-04 | 6.6205E-05 | -1.3484E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.26 | mm | 0.013 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.97 | mm | 0.0318 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -33.81 | mm | 0.27 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.13 | mm | 0.137 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.62 | mm | 0.045 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
