# Infrared lens, 4 elements, 2.33 mm, f/2.5

- lens: US10768394B2/embodiment-3
- source: US10768394B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 2.33
- f_number: 2.5
- half_field_deg: 37.1
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 2.33 mm at f/2.5, with a half field of 37.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.969 | 0.167 | 1.564 / 30.2 | element 1, asphere |
| 2 | -1.013 | -0.099 | air | asphere |
| 3 | infinity | 0.378 | air | stop |
| 4 | -66.506 | 0.597 | 1.534 / 62.9 | element 2, asphere |
| 5 | 187.496 | 0.644 | air | asphere |
| 6 | 1.914 | 1.294 | 1.535 / 56 | element 3, asphere |
| 7 | -1.152 | 0.533 | air | asphere |
| 8 | -0.533 | 0.983 | 1.618 / 22.5 | element 4, asphere |
| 9 | -0.796 | 0.853 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.7127 | 1.5343E-01 | 9.8776E-02 | -3.8615E-01 | 6.266E-01 | 0 | 0 | 0 |
| 2 | 1.2562 | 4.1382E-01 | 7.1032E-01 | -1.1958E+00 | 3.9484E+00 | 0 | 0 | 0 |
| 4 | 53.533 | -4.3869E-01 | 1.0544E-01 | 5.8565E-01 | -3.9238E+00 | 4.346E+00 | 0 | 0 |
| 5 | -99 | -5.7129E-01 | 5.1366E-01 | -1.107E+00 | 1.8482E+00 | -1.9529E+00 | 8.1758E-01 | 0 |
| 6 | -3.3123 | -1.218E-01 | -9.4496E-02 | 1.6148E-01 | -2.9314E-01 | 2.1982E-01 | -5.1148E-02 | 0 |
| 7 | -0.8387 | 1.6798E-01 | -2.2911E-01 | 1.1702E-01 | -1.3902E-02 | -1.4116E-02 | 5.5634E-03 | 0 |
| 8 | -2.0421 | 2.6292E-03 | -1.1546E-01 | 1.5383E-01 | -7.8205E-02 | 1.9236E-02 | -1.8698E-03 | 0 |
| 9 | -2.2389 | 1.8461E-02 | -2.6747E-02 | 1.5007E-02 | -4.8637E-03 | 5.9645E-04 | 7.3573E-05 | -1.7674E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.33 | mm | 0.00932 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 107.18 | mm | 0.857 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -91.88 | mm | 0.735 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.58 | mm | 0.0126 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.13 | mm | 0.049 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
