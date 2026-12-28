# Infrared lens, 4 elements, 1.59 mm, f/1.61

- lens: US10634873B2/embodiment-4
- source: US10634873B2
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.59
- f_number: 1.61
- half_field_deg: 45
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.59 mm at f/1.61, with a half field of 45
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
| 1 | 1.242 | 0.365 | 1.641 / 19.5 | element 1, asphere |
| 2 | 1.073 | 0.207 | air | asphere |
| 3 | infinity | 0.053 | air | stop |
| 4 | -2.958 | 0.397 | 1.641 / 19.5 | element 2, asphere |
| 5 | -1.04 | 0.772 | air | asphere |
| 6 | -0.813 | 0.531 | 1.641 / 19.5 | element 3, asphere |
| 7 | -0.604 | 0.01 | air | asphere |
| 8 | 1.278 | 0.555 | 1.641 / 19.5 | element 4, asphere |
| 9 | 0.753 | 0.6 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.60399 | 2.4218E-01 | 3.6557E-01 | -4.3131E-01 | 1.269E+00 | 0 | 0 | 0 |
| 2 | -5.0265 | 1.0636E+00 | 2.2335E+00 | -1.1485E+01 | 5.609E+01 | 0 | 0 | 0 |
| 4 | 12.585 | -1.5753E-01 | -1.9142E+00 | 1.6396E+01 | -9.1465E+01 | 1.3354E+02 | 0 | 0 |
| 5 | -12.856 | -1.4941E+00 | 2.9042E+00 | 2.7618E+00 | -8.8844E+01 | 3.2034E+02 | -4.1379E+02 | 0 |
| 6 | -0.54814 | 2.2866E-01 | -3.2073E-01 | -8.2726E-01 | 2.5898E+00 | -2.0211E+00 | 6.6296E-01 | 0 |
| 7 | -1.1315 | 3.0196E-01 | -1.2726E+00 | 2.6891E+00 | -4.1102E+00 | 3.3323E+00 | -9.5129E-01 | 0 |
| 8 | -1.8645 | -4.8631E-02 | -7.5137E-02 | 9.5695E-02 | -5.1304E-02 | 1.212E-02 | -1.004E-03 | 0 |
| 9 | -6.8699 | 4.3969E-02 | -2.0916E-01 | 2.0274E-01 | -1.1586E-01 | 4.1039E-02 | -8.4306E-03 | 7.5589E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.59 | mm | 0.00636 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -79.04 | mm | 0.632 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.84 | mm | 0.0147 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
