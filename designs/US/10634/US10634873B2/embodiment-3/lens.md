# Infrared lens, 4 elements, 1.62 mm, f/1.65

- lens: US10634873B2/embodiment-3
- source: US10634873B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.62
- f_number: 1.65
- half_field_deg: 45
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.62 mm at f/1.65, with a half field of 45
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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.093 | 0.341 | 1.634 / 20.4 | element 1, asphere |
| 2 | 1.087 | 0.177 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | -2.588 | 0.401 | 1.634 / 20.4 | element 2, asphere |
| 5 | -1.074 | 0.711 | air | asphere |
| 6 | -0.806 | 0.581 | 1.634 / 20.4 | element 3, asphere |
| 7 | -0.637 | 0.03 | air | asphere |
| 8 | 1.619 | 0.649 | 1.634 / 20.4 | element 4, asphere |
| 9 | 1.093 | 0.549 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.10215 | 1.9975E-01 | 4.0285E-01 | -5.3972E-01 | 2.0449E+00 | 0 | 0 | 0 |
| 2 | -16.051 | 2.0097E+00 | -5.0791E+00 | 1.9253E+01 | -9.2315E+00 | 0 | 0 | 0 |
| 4 | 6.9732 | -3.8666E-02 | -4.3589E+00 | 4.8798E+01 | -2.6927E+02 | 5.256E+02 | 0 | 0 |
| 5 | -34.932 | -2.9353E+00 | 2.0386E+01 | -1.127E+02 | 3.7089E+02 | -6.6034E+02 | 4.6252E+02 | 0 |
| 6 | -0.51586 | -7.8159E-02 | 9.6612E-01 | -3.9972E+00 | 8.4049E+00 | -7.9789E+00 | 2.9939E+00 | 0 |
| 7 | -1.0198 | 8.9721E-02 | -4.3741E-01 | 7.088E-01 | -1.0647E+00 | 7.9482E-01 | -1.5188E-01 | 0 |
| 8 | -1.2692 | 1.1532E-02 | -1.5648E-01 | 1.4892E-01 | -7.0741E-02 | 1.6068E-02 | -1.3678E-03 | -3.8834E-04 |
| 9 | -6.9369 | -1.7541E-03 | -5.9643E-02 | -1.4983E-02 | 4.8039E-02 | -2.5006E-02 | 5.231E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.62 | mm | 0.00648 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.75 | mm | 0.118 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.05 | mm | 0.0164 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.2 | mm | 0.0816 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
