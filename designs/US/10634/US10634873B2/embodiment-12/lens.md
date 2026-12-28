# Infrared lens, 4 elements, 1.03 mm, f/1.5

- lens: US10634873B2/embodiment-12
- source: US10634873B2
- example: Embodiment 12, TABLE-US-00043 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.03
- f_number: 1.5
- half_field_deg: 42.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.03 mm at f/1.5, with a half field of 42.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.422 | 0.846 | 1.618 / 22.5 | element 1, asphere |
| 2 | 0.765 | 0.222 | air | asphere |
| 3 | infinity | 0.049 | air | stop |
| 4 | -7.695 | 0.56 | 1.618 / 22.5 | element 2, asphere |
| 5 | -0.466 | 0.135 | air | asphere |
| 6 | -0.271 | 0.353 | 1.634 / 20.4 | element 3, asphere |
| 7 | -0.776 | 0.03 | air | asphere |
| 8 | 0.51 | 0.759 | 1.535 / 56 | element 4, asphere |
| 9 | -8.998 | 0.535 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.4869 | 4.2236E-01 | -2.7562E-01 | 2.505E-01 | 0 | 0 | 0 | 0 |
| 2 | -0.47587 | 5.9226E-01 | 4.2114E+00 | -2.3869E+01 | 0 | 0 | 0 | 0 |
| 4 | 99 | -1.4291E+00 | 1.4924E+01 | -2.7186E+02 | 1.1921E+03 | 0 | 0 | 0 |
| 5 | -0.74153 | 1.6574E+00 | -1.1222E+01 | 4.5152E+01 | -7.4246E+01 | -1.0727E+02 | 3.4937E+02 | 0 |
| 6 | -2.5394 | 4.5493E-01 | -1.7076E+01 | 1.0074E+02 | -2.4822E+02 | 3.0275E+02 | -1.5186E+02 | 0 |
| 7 | -0.45848 | -2.231E-01 | 5.2812E-01 | -1.0538E+01 | 4.2676E+01 | -6.4731E+01 | 3.6523E+01 | 0 |
| 8 | -5.3201 | 5.9458E-01 | -2.3503E+00 | 3.6851E+00 | -2.6567E+00 | 7.2622E-01 | 0 | 0 |
| 9 | 35.645 | 6.105E-01 | -1.1581E+00 | -2.1566E+00 | 9.2076E+00 | -1.1452E+01 | 6.2329E+00 | -1.2626E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.03 | mm | 0.006 | printed | TABLE-US-00043 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.27 | mm | 0.0422 | printed | TABLE-US-00043 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.78 | mm | 0.00624 | printed | TABLE-US-00043 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.9 | mm | 0.051 | printed | TABLE-US-00043 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.93 | mm | 0.00744 | printed | TABLE-US-00043 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms, object
  distance, wavelength.
