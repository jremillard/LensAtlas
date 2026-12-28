# Infrared lens, 4 elements, 6.95 mm, f/2.8

- lens: US8891178B2/embodiment-8
- source: US8891178B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 6.95
- f_number: 2.8
- half_field_deg: 22.1
- wavelength_um: 0.8
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Optical lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 6.95 mm at f/2.8, with a half field of 22.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.8 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.7563 | 1.502 | 1.507 | element 1, asphere |
| 2 | 10.4615 | 1.782 | air | asphere |
| 3 | infinity | 0.282 | air | stop |
| 4 | -2.55687 | 2.2 | 1.507 | element 2, asphere |
| 5 | -6.9598 | 0.094 | air | asphere |
| 6 | 2.80321 | 2.5 | 1.511 | element 3, asphere |
| 7 | -1.6188 | 0.184 | air | asphere |
| 8 | -1.2725 | 1.915 | 1.571 | element 4, asphere |
| 9 | -4.4928 | 2 | air | asphere |
| 10 | infinity | 0.3 | 1.51 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.4 | 1.51 |  |
| 13 | infinity | 2.004 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.33581 | 1.21569E-02 | -1.45133E-04 | 6.01263E-05 | -1.86198E-07 | 0 | 0 |
| 2 | -99 | 3.20996E-02 | -3.966E-03 | 1.68541E-03 | -2.08963E-04 | 0 | 0 |
| 4 | -0.243506 | 3.81453E-02 | -1.78805E-02 | 1.5896E-02 | -1.77168E-02 | 1.13271E-02 | -3.02677E-03 |
| 5 | -0.540645 | -1.21312E-02 | -8.53043E-04 | -3.77406E-04 | 7.07523E-05 | 7.58292E-07 | -1.824E-06 |
| 6 | -1.43108 | -1.78945E-02 | 2.6631E-03 | -8.89249E-04 | 6.82978E-05 | 0 | 0 |
| 7 | -2.30531 | 2.37627E-03 | 1.92826E-03 | -8.43278E-04 | 9.61616E-05 | 0 | 0 |
| 8 | -1.71526 | 2.44983E-02 | -3.51763E-03 | 2.65369E-04 | 7.67337E-06 | 0 | 0 |
| 9 | -6.73273 | 7.68624E-03 | 3.34691E-04 | -2.21632E-04 | 1.29792E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.95 | mm | 0.0278 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.58 | mm | 0.0766 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.97 | mm | 0.0318 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 33.08 | mm | 0.265 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, Abbe numbers, wavelength.
- Indices and focal lengths are for 800 nm; no Abbe numbers are printed.
