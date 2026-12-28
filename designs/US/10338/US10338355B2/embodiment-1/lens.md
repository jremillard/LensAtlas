# Infrared lens, 3 elements, 1.87 mm, f/2.16

- lens: US10338355B2/embodiment-1
- source: US10338355B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.87
- f_number: 2.16
- half_field_deg: 35
- wavelength_um: 0.91
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens assembly". It has 3 elements
and 6 aspheric surfaces. The focal length is 1.87 mm at f/2.16, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.91 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.601 | 0.62 | 1.567 / 30.2 | element 1, asphere |
| 2 | -2.379 | -0.039 | air | asphere |
| 3 | infinity | 0.551 | air | stop |
| 4 | -0.644 | 0.296 | 1.635 / 20.4 | element 2, asphere |
| 5 | -0.48 | 0.035 | air | asphere |
| 6 | 2.258 | 0.421 | 1.635 / 20.4 | element 3, asphere |
| 7 | 0.763 | 0.5 | air | asphere |
| 8 | infinity | 0.21 | 1.509 / 64.2 |  |
| 9 | infinity | 0.261 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.2356 | -1.851E-01 | -5.1506E-02 | -5.6881E-01 | 6.0148E-01 | 0 | 0 | 0 |
| 2 | 4.607 | -4.9539E-01 | 3.6995E+00 | -2.1811E+01 | 4.9523E+01 | 0 | 0 | 0 |
| 4 | -6.98 | -2.657E+00 | 5.7899E+00 | -3.3254E+01 | 4.0216E+02 | -1.3893E+03 | 1.503E+03 | 0 |
| 5 | -8.5532 | -6.1467E+00 | 4.6923E+01 | -2.5934E+02 | 8.714E+02 | -1.4452E+03 | 9.1666E+02 | 0 |
| 6 | -20.716 | -6.7233E-01 | 2.9635E+00 | -7.535E+00 | 1.2806E+01 | -1.3791E+01 | 8.4612E+00 | -2.2556E+00 |
| 7 | -8.6803 | -2.5359E-01 | 2.0425E-01 | 3.1201E-01 | -1.0616E+00 | 1.1679E+00 | -5.6373E-01 | 9.5664E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.00748 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.29 | mm | 0.0183 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.75 | mm | 0.014 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.04 | mm | 0.0163 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms,
  wavelength.
