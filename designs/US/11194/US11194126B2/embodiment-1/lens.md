# Infrared lens, 5 elements, 0.73 mm, f/1.5

- lens: US11194126B2/embodiment-1
- source: US11194126B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.73
- f_number: 1.5
- half_field_deg: 52.8
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5
elements and 10 aspheric surfaces. The focal length is 0.73 mm at f/1.5, with a half field of 52.8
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
- Half field: 52.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.217 | 0.55 | 1.641 / 19.5 | element 1, asphere |
| 2 | 2.388 | 0.06 | air | asphere |
| 3 | -9.018 | 0.182 | 1.535 / 56 | element 2, asphere |
| 4 | 1.489 | 0.516 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | 126.317 | 0.512 | 1.594 / 26 | element 3, asphere |
| 7 | -0.475 | 0.152 | air | asphere |
| 8 | -0.267 | 0.329 | 1.594 / 26 | element 4, asphere |
| 9 | -0.672 | 0.01 | air | asphere |
| 10 | 0.508 | 0.57 | 1.594 / 26 | element 5, asphere |
| 11 | 4.305 | 0.523 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.19266 | 1.4723E-01 | -1.3614E-01 | 5.9312E-02 | 0 | 0 | 0 | 0 |
| 2 | 3.0338 | 3.4252E-03 | 2.2085E-01 | -8.5589E-02 | 0 | 0 | 0 | 0 |
| 3 | 95.526 | 1.0811E+00 | -1.0739E+00 | 1.6562E+00 | 0 | 0 | 0 | 0 |
| 4 | -0.062717 | 2.2527E+00 | -4.0918E+00 | 1.6138E+01 | 0 | 0 | 0 | 0 |
| 6 | -99 | -1.2285E+00 | 5.7109E+00 | -1.0084E+02 | 3.1395E+02 | 0 | 0 | 0 |
| 7 | -0.89422 | 1.2899E+00 | -9.7248E+00 | 3.8018E+01 | -5.9261E+01 | -8.9557E+01 | 2.6284E+02 | 0 |
| 8 | -2.6011 | 2.177E-01 | -1.1885E+01 | 6.4982E+01 | -1.3194E+02 | 1.1776E+02 | -3.7366E+01 | 0 |
| 9 | -0.75366 | -4.3537E-01 | 1.2972E+00 | -8.5803E+00 | 2.576E+01 | -3.2418E+01 | 1.6291E+01 | 0 |
| 10 | -4.2023 | 1.9967E-01 | -2.8715E-02 | -8.5522E-01 | 1.1009E+00 | -4.656E-01 | 0 | 0 |
| 11 | -87.516 | 6.1715E-01 | -1.3647E+00 | 1.3958E+00 | -1.9817E+00 | 3.0166E+00 | -2.4155E+00 | 7.1036E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.73 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 21.4 | mm | 0.171 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.37 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.07 | mm | 0.00856 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 0.92 | mm | 0.00736 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
