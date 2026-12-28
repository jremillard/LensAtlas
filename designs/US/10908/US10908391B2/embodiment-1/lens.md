# Infrared lens, 4 elements, 1.86 mm, f/1.11

- lens: US10908391B2/embodiment-1
- source: US10908391B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.86
- f_number: 1.11
- half_field_deg: 38.8
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 1.86 mm at f/1.11, with a half field of 38.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.27 | air | stop |
| 2 | 1.103 | 0.298 | 1.617 / 23.5 | element 1, asphere |
| 3 | 1.073 | 0.277 | air | asphere |
| 4 | 1.661 | 0.527 | 1.617 / 23.5 | element 2, asphere |
| 5 | -16.584 | 0.215 | air | asphere |
| 6 | -1.331 | 0.365 | 1.617 / 23.5 | element 3, asphere |
| 7 | -1.107 | 0.03 | air | asphere |
| 8 | 0.78 | 0.25 | 1.617 / 23.5 | element 4, asphere |
| 9 | 0.716 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.508 / 64.2 |  |
| 11 | infinity | 0.327 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1806 | 9.7721E-02 | -9.2995E-01 | 3.5615E+00 | -7.5211E+00 | 7.8463E+00 | -3.2932E+00 | 0 |
| 3 | -10.654 | 7.1685E-01 | -1.8659E+00 | 3.4119E+00 | -4.6549E+00 | 3.4924E+00 | -1.238E+00 | 0 |
| 4 | 0.25002 | -2.3706E-01 | 1.1358E+00 | -5.2154E+00 | 1.1905E+01 | -1.4152E+01 | 6.159E+00 | 0 |
| 5 | -32.596 | 2.1241E-02 | -7.2013E-02 | -1.8384E+00 | 4.7243E+00 | -4.6829E+00 | 1.6423E+00 | 0 |
| 6 | -0.40183 | 5.3617E-01 | -1.3148E+00 | -1.1737E+00 | 1.0729E+01 | -1.6648E+01 | 1.087E+01 | -2.6867E+00 |
| 7 | -0.44095 | 2.0555E-01 | -1.239E+00 | 4.5784E+00 | -8.9943E+00 | 1.1303E+01 | -7.3983E+00 | 1.8513E+00 |
| 8 | -1.0229 | -9.4572E-01 | 1.3225E+00 | -3.1342E+00 | 5.3894E+00 | -5.2492E+00 | 2.505E+00 | -4.4784E-01 |
| 9 | -4.7147 | 2.3313E-01 | -1.4145E+00 | 2.4735E+00 | -2.4434E+00 | 1.3956E+00 | -4.3662E-01 | 5.8604E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.86 | mm | 0.00744 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 22.9 | mm | 0.183 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.47 | mm | 0.0198 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.58 | mm | 0.0526 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 28.41 | mm | 0.227 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element4` (calculated 28.8333): printed 28.41, table gives 28.83; weak
  meniscus element, very sensitive to the rounding of radii and index.
