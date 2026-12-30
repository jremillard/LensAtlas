# Infrared lens, 5 elements, 0.74 mm, f/1.9

- lens: US11194126B2/embodiment-8
- source: US11194126B2
- example: Embodiment 8, TABLE-US-00028 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.74
- f_number: 1.9
- half_field_deg: 65
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5
elements and 10 aspheric surfaces. The focal length is 0.74 mm at f/1.9, with a half field of 65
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.995 | 0.507 | 1.641 / 19.5 | element 1, asphere |
| 2 | 0.606 | 1.206 | air | asphere |
| 3 | 4.583 | 1.446 | 1.641 / 19.5 | element 2, asphere |
| 4 | -3.676 | 0.068 | air | asphere |
| 5 | infinity | 0.02 | air | stop |
| 6 | 2.498 | 0.716 | 1.567 / 28.2 | element 3, asphere |
| 7 | -0.716 | 0.021 | air | asphere |
| 8 | -1.331 | 0.421 | 1.641 / 19.5 | element 4, asphere |
| 9 | 0.961 | 0.099 | air | asphere |
| 10 | 1.873 | 0.739 | 1.535 / 56 | element 5, asphere |
| 11 | -0.92 | 1.188 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.0419 | -7.0793E-04 | 4.0931E-04 | -4.4892E-05 | 2.3976E-05 | 0 | 0 | 0 |
| 2 | -1.8729 | 5.2447E-01 | -3.5985E-01 | 2.7573E-01 | -1.0468E-01 | 4.7892E-03 | 0 | 0 |
| 3 | 20.463 | -1.4968E-01 | -9.2746E-02 | -7.5139E-02 | 2.6124E-02 | 0 | 0 | 0 |
| 4 | -70.053 | -7.2665E-01 | 1.1324E+00 | 6.9249E-02 | -1.8511E+00 | 0 | 0 | 0 |
| 6 | -7.3994 | -4.9888E-01 | 1.1182E+00 | -4.7676E-01 | -7.0356E+00 | 1.6406E+01 | -1.6718E+01 | 0 |
| 7 | -0.68229 | 7.737E-01 | -3.3035E+00 | 1.2496E+01 | -3.5353E+01 | 4.5285E+01 | -2.2837E+01 | 0 |
| 8 | 2.1175 | -4.5533E-01 | 7.8637E-02 | 2.047E+00 | -1.9677E+00 | -2.1298E+01 | 2.8679E+01 | 0 |
| 9 | -7.2034 | -5.9351E-01 | 1.1314E+00 | -2.9623E+00 | 4.4137E+00 | -4.0322E+00 | 1.9848E+00 | -3.8229E-01 |
| 10 | 1.978 | -2.1266E-01 | 1.1499E-01 | -6.9089E-01 | 9.6324E-01 | -7.9438E-01 | 2.7962E-01 | -3.6881E-02 |
| 11 | -1.0023 | 2.0321E-01 | -4.113E-02 | 6.6517E-01 | -1.315E+00 | 1.0597E+00 | -4.1166E-01 | 6.3205E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.74 | mm | 0.006 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.29 | mm | 0.0103 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.42 | mm | 0.0274 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.07 | mm | 0.00856 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.81 | mm | 0.00648 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A16 of surfaces 2, 4, 8, 9
  are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
