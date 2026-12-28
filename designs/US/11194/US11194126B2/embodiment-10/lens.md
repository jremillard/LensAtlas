# Infrared lens, 5 elements, 1.63 mm, f/1.84

- lens: US11194126B2/embodiment-10
- source: US11194126B2
- example: Embodiment 10, TABLE-US-00036 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.63
- f_number: 1.84
- half_field_deg: 51.9
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5
elements and 10 aspheric surfaces. The focal length is 1.63 mm at f/1.84, with a half field of 51.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.054 | air | stop |
| 2 | 100 | 0.46 | 1.634 / 20.4 | element 1, asphere |
| 3 | -1.453 | 0.116 | air | asphere |
| 4 | -4.75 | 0.2 | 1.634 / 20.4 | element 2, asphere |
| 5 | -6.579 | -0.3 | air | asphere |
| 6 | infinity | 0.551 | air |  |
| 7 | -0.457 | 0.391 | 1.634 / 20.4 | element 3, asphere |
| 8 | -0.618 | 0.02 | air | asphere |
| 9 | 2.689 | 1.246 | 1.535 / 56 | element 4, asphere |
| 10 | -0.597 | 0.02 | air | asphere |
| 11 | -6.624 | 0.2 | 1.617 / 23.5 | element 5, asphere |
| 12 | 0.81 | 0.744 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -99 | -4.876E-01 | 5.1838E+00 | -5.6953E+01 | 2.2889E+02 | -1.9035E+02 | -7.8781E+02 | 0 |
| 3 | 0.30931 | -4.9878E-01 | -4.0271E+00 | 3.7908E+01 | -1.9718E+02 | 5.0104E+02 | -5.1953E+02 | 0 |
| 4 | 39.799 | -8.2035E-01 | -2.81E+00 | 9.1139E+00 | -3.4928E+01 | 4.0098E+01 | 0 | 0 |
| 5 | 54.395 | -3.1468E-01 | 3.8839E-01 | -5.7184E+00 | 1.1659E+01 | -7.507E+00 | 0 | 0 |
| 7 | -2.8715 | -1.923E+00 | 1.2498E+01 | -4.9572E+01 | 1.1216E+02 | -1.2799E+02 | 5.6616E+01 | 0 |
| 8 | -3.1914 | -8.7783E-01 | 3.5519E+00 | -1.0085E+01 | 1.6388E+01 | -1.3103E+01 | 3.9913E+00 | 0 |
| 9 | 0.90092 | -2.1859E-02 | -3.183E-01 | 4.3197E-01 | -2.6829E-01 | 7.7567E-02 | -7.4802E-03 | 0 |
| 10 | -3.2861 | -2.7462E-01 | 5.0306E-01 | -6.6048E-01 | 5.07E-01 | -2.0254E-01 | 3.5924E-02 | -1.1242E-03 |
| 11 | -0.091177 | -1.8549E-01 | 2.4512E-01 | -1.3311E-01 | 4.3456E-02 | -9.0792E-03 | 1.112E-03 | -5.7144E-05 |
| 12 | -3.1556 | -4.4475E-01 | 5.0764E-01 | -3.8087E-01 | 1.7646E-01 | -4.7978E-02 | 6.9142E-03 | -4.011E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.63 | mm | 0.00652 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -28.14 | mm | 0.225 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -52.19 | mm | 0.418 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.05 | mm | 0.0084 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.16 | mm | 0.00928 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element3` (calculated -47.9508): element 3 is a very weak meniscus, and
  rounding of the 3-decimal radii -0.457/-0.618 alone spans its focal length (printed -52.19,
  calculated -47.95).
