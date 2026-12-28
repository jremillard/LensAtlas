# Infrared lens, 4 elements, 1.84 mm, f/2

- lens: US10634873B2/embodiment-7
- source: US10634873B2
- example: Embodiment 7, TABLE-US-00024 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.84
- f_number: 2
- half_field_deg: 35
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.84 mm at f/2, with a half field of 35
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.005 | 0.374 | 1.618 / 22.5 | element 1, asphere |
| 2 | 1.344 | 0.209 | air | asphere |
| 3 | infinity | 0.163 | air | stop |
| 4 | -2.924 | 0.689 | 1.618 / 22.5 | element 2, asphere |
| 5 | -1.005 | 0.229 | air | asphere |
| 6 | -0.34 | 0.347 | 1.618 / 22.5 | element 3, asphere |
| 7 | -0.73 | 0.03 | air | asphere |
| 8 | 0.778 | 0.893 | 1.618 / 22.5 | element 4, asphere |
| 9 | 3.09 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.508 / 64.2 |  |
| 11 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.5963 | 2.0767E-01 | 1.8033E-01 | 3.7078E-01 | 0 | 0 | 0 |
| 2 | 3.5943 | -3.4294E-02 | 1.6371E-01 | -3.476E+00 | 0 | 0 | 0 |
| 4 | -3.322 | -5.8724E-01 | -1.0831E+00 | 8.881E-02 | -3.563E+01 | 0 | 0 |
| 5 | 0.036458 | -9.8875E-02 | -8.7868E-01 | -2.4206E+00 | 1.9241E+01 | -3.5364E+01 | 2.3156E+01 |
| 6 | -1.9412 | 4.7519E-01 | -9.5533E+00 | 3.6391E+01 | -5.8023E+01 | 4.4998E+01 | -1.4167E+01 |
| 7 | -0.99475 | 2.888E-01 | -2.0738E+00 | 5.246E+00 | -5.3727E+00 | 2.0601E+00 | 0 |
| 8 | -4.5839 | -7.3312E-02 | 9.1987E-02 | -5.5296E-02 | 1.1194E-02 | -1.9353E-03 | 0 |
| 9 | 0.38486 | -4.6224E-02 | -1.4985E-01 | 2.5475E-01 | -1.9055E-01 | 6.412E-02 | -8.22E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.84 | mm | 0.00736 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.53 | mm | 0.0362 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.56 | mm | 0.0125 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.47 | mm | 0.0118 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
