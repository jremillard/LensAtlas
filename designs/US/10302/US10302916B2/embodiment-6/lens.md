# Infrared lens, 4 elements, 3.34 mm, f/1.4

- lens: US10302916B2/embodiment-6
- source: US10302916B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.34
- f_number: 1.4
- half_field_deg: 34.2
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.34 mm at f/1.4, with a half field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.178 | air | stop |
| 2 | 2.67 | 0.834 | 1.526 / 55.9 | element 1, asphere |
| 3 | infinity | 0.402 | air | asphere |
| 4 | 5.321 | 0.297 | 1.637 / 20.4 | element 2, asphere |
| 5 | 5.766 | 0.728 | air | asphere |
| 6 | -0.797 | 0.418 | 1.619 / 23.5 | element 3, asphere |
| 7 | -1.012 | 0.035 | air | asphere |
| 8 | 1.504 | 1.046 | 1.619 / 23.5 | element 4, asphere |
| 9 | 1.901 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.51 / 64.2 |  |
| 11 | infinity | 0.134 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -11.503 | 5.207E-02 | -2.9972E-02 | -1.453E-02 | 1.6956E-02 | -7.619E-03 | 0 | 0 |
| 3 | 0 | -3.4639E-02 | -5.6776E-02 | 3.2374E-02 | -1.1019E-02 | 1.0874E-03 | 0 | 0 |
| 4 | -8.3773 | 5.5213E-02 | -3.1358E-01 | 3.5994E-01 | -3.015E-01 | 1.3672E-01 | -2.2852E-02 | 0 |
| 5 | -77.683 | 1.2318E-01 | -2.1894E-01 | 9.4718E-02 | 5.7152E-02 | -1.1036E-01 | 5.6043E-02 | -9.2765E-03 |
| 6 | -0.95384 | 5.0771E-01 | -7.1868E-01 | 6.4641E-01 | -3.1373E-01 | 8.5488E-02 | -1.0742E-02 | 1.6268E-04 |
| 7 | -0.64748 | 1.9571E-01 | -3.4654E-01 | 5.5198E-01 | -5.5603E-01 | 3.3585E-01 | -1.0079E-01 | 1.1587E-02 |
| 8 | -2.2368 | -1.2904E-01 | 8.1532E-02 | -3.2349E-02 | 6.2364E-03 | -9.2127E-06 | -1.9075E-04 | 2.045E-05 |
| 9 | -0.68599 | -1.3502E-01 | 6.3085E-02 | -2.6308E-02 | 6.8733E-03 | -1.0197E-03 | 7.0649E-05 | -1.3392E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.34 | mm | 0.0134 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.07 | mm | 0.0406 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 85.9 | mm | 0.687 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.82 | mm | 0.191 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.8 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element3` (calculated -23.6121): element 3 is a weak lens; its printed focal
  length is very sensitive to the rounding of radii, thickness and index (calculated -23.61, printed
  -23.82).
