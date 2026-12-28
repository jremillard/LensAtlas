# Infrared lens, 5 elements, 1.14 mm, f/1.77

- lens: US11194126B2/embodiment-6
- source: US11194126B2
- example: Embodiment 6, TABLE-US-00020 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.14
- f_number: 1.77
- half_field_deg: 54.9
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5
elements and 10 aspheric surfaces. The focal length is 1.14 mm at f/1.77, with a half field of 54.9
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
- Half field: 54.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.048 | air | stop |
| 2 | -4.356 | 0.387 | 1.634 / 20.4 | element 1, asphere |
| 3 | -7.013 | 0.042 | air | asphere |
| 4 | 1.002 | 0.274 | 1.634 / 20.4 | element 2, asphere |
| 5 | -1.878 | 0.173 | air | asphere |
| 6 | -0.311 | 0.3 | 1.634 / 20.4 | element 3, asphere |
| 7 | -0.298 | 0.03 | air | asphere |
| 8 | -0.416 | 0.6 | 1.634 / 20.4 | element 4, asphere |
| 9 | -0.602 | 0.03 | air | asphere |
| 10 | 6.629 | 0.644 | 1.634 / 20.4 | element 5, asphere |
| 11 | 4.349 | 0.531 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -66.286 | -6.6146E-01 | 2.859E-01 | -2.477E+01 | 3.9796E+01 | 0 | 0 | 0 |
| 3 | 85.105 | -4.7728E+00 | 1.298E+01 | -3.4354E+01 | 5.7651E+01 | 0 | 0 | 0 |
| 4 | 1.1924 | -3.5176E+00 | -5.0153E+00 | 6.3931E+01 | -6.4942E+02 | 2.4086E+03 | -2.7434E+03 | 0 |
| 5 | -13.753 | 1.6431E+00 | -1.5554E+01 | 3.7706E+01 | -4.0759E+01 | 2.0889E+01 | -4.1286E+00 | 0 |
| 6 | -1.986 | 1.3978E+00 | -5.7526E+00 | 1.7781E+01 | -2.8142E+01 | 2.0967E+01 | -7.0341E+00 | 8.437E-01 |
| 7 | -4.4107 | -1.0957E+00 | 7.573E+00 | -1.5103E+01 | 1.1592E+01 | -3.0304E+00 | 0 | 0 |
| 8 | -11.618 | -2.0417E+00 | 2.1846E+00 | 1.9978E+01 | -6.7018E+01 | 8.4291E+01 | -4.678E+01 | 9.2267E+00 |
| 9 | -4.2348 | -1.6276E+00 | 4.0717E+00 | -8.7697E+00 | 1.2395E+01 | -9.1051E+00 | 3.1802E+00 | -4.2001E-01 |
| 10 | 9.916 | 3.7306E-01 | -5.4487E-01 | 4.8146E-01 | -2.5336E-01 | 7.5232E-02 | -1.1673E-02 | 7.0586E-04 |
| 11 | 4.3008 | -7.1179E-02 | -3.9304E-01 | 1.1478E+00 | -1.7498E+00 | 1.7238E+00 | -1.0877E+00 | 4.1481E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -8.6158E-02 | 7.4326E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.14 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -19.22 | mm | 0.154 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.07 | mm | 0.00856 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.13 | mm | 0.00904 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.5 | mm | 0.068 | printed | TABLE-US-00020 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.39 | mm | 0.179 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
