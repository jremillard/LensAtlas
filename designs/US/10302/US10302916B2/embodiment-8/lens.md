# Infrared lens, 4 elements, 3.31 mm, f/1.39

- lens: US10302916B2/embodiment-8
- source: US10302916B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.31
- f_number: 1.39
- half_field_deg: 33.6
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.31 mm at f/1.39, with a half field of 33.6 degrees.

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
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.209 | air | stop |
| 2 | 2.537 | 0.886 | 1.536 / 55.9 | element 1, asphere |
| 3 | -45.917 | 0.127 | air | asphere |
| 4 | infinity | 0.296 | air |  |
| 5 | -160.409 | 0.29 | 1.637 / 20.4 | element 2, asphere |
| 6 | infinity | 0.607 | air | asphere |
| 7 | -0.797 | 0.443 | 1.597 / 26 | element 3, asphere |
| 8 | -1.032 | -0.604 | air | asphere |
| 9 | infinity | 0.663 | air |  |
| 10 | 1.545 | 1.083 | 1.637 / 20.4 | element 4, asphere |
| 11 | 1.939 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.51 / 64.2 |  |
| 13 | infinity | 0.103 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.1072 | 5.2168E-02 | -2.7958E-02 | -1.0335E-02 | 1.6346E-02 | -8.3555E-03 | 0 | 0 |
| 3 | -90 | -1.9776E-02 | -5.6625E-02 | 2.5371E-02 | -8.0317E-03 | 7.0525E-04 | 0 | 0 |
| 5 | 6 | 6.5309E-02 | -3.2469E-01 | 3.529E-01 | -2.965E-01 | 1.3723E-01 | -2.2849E-02 | 0 |
| 6 | 0 | 1.1035E-01 | -2.1014E-01 | 9.4168E-02 | 5.5595E-02 | -1.0989E-01 | 5.6059E-02 | -9.2753E-03 |
| 7 | -0.98313 | 5.1474E-01 | -7.2332E-01 | 6.4631E-01 | -3.1418E-01 | 8.5709E-02 | -1.08E-02 | 1.6441E-04 |
| 8 | -0.62786 | 1.8858E-01 | -3.4399E-01 | 5.5306E-01 | -5.5708E-01 | 3.3611E-01 | -1.0081E-01 | 1.1588E-02 |
| 10 | -1.5117 | -1.5041E-01 | 8.4983E-02 | -3.1988E-02 | 6.0965E-03 | -1.7241E-05 | -2.0378E-04 | 2.4137E-05 |
| 11 | -1.7857 | -1.1613E-01 | 6.2274E-02 | -2.6136E-02 | 6.8299E-03 | -9.9558E-04 | 5.9324E-05 | 1.6104E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.31 | mm | 0.0132 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.51 | mm | 0.0361 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -251.7 | mm | 2.01 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.76 | mm | 0.158 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.76 | mm | 0.0461 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
