# Infrared lens, 4 elements, 1.82 mm, f/2

- lens: US10634873B2/embodiment-8
- source: US10634873B2
- example: Embodiment 8, TABLE-US-00028 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.82
- f_number: 2
- half_field_deg: 35
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.82 mm at f/2, with a half field of 35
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
| 1 | 1.086 | 0.547 | 1.634 / 20.4 | element 1, asphere |
| 2 | 1.313 | 0.164 | air | asphere |
| 3 | infinity | 0.145 | air | stop |
| 4 | -2.887 | 0.72 | 1.617 / 23.5 | element 2, asphere |
| 5 | -0.908 | 0.193 | air | asphere |
| 6 | -0.334 | 0.313 | 1.634 / 20.4 | element 3, asphere |
| 7 | -0.679 | 0.03 | air | asphere |
| 8 | 0.774 | 0.782 | 1.617 / 23.5 | element 4, asphere |
| 9 | 2.881 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.508 / 64.2 |  |
| 11 | infinity | 0.164 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.1773 | 2.0869E-01 | 1.0093E-01 | 1.9955E-01 | 0 | 0 | 0 |
| 2 | 4.2787 | -9.8939E-02 | -1.6956E-01 | -4.9746E+00 | 0 | 0 | 0 |
| 4 | 14.436 | -5.5609E-01 | -1.1558E+00 | -1.9035E-02 | -5.522E+01 | 0 | 0 |
| 5 | -0.016411 | -2.3617E-01 | 1.5467E-01 | -6.1069E+00 | 2.7565E+01 | -4.7288E+01 | 2.9985E+01 |
| 6 | -2.0087 | -1.8137E-01 | -3.4733E+00 | 1.4158E+01 | -1.8049E+01 | 9.0815E+00 | -1.2211E+00 |
| 7 | -1.0909 | 2.0326E-01 | -9.9821E-01 | 2.6426E+00 | -2.92E+00 | 1.2296E+00 | 0 |
| 8 | -5.3036 | 3.663E-02 | -3.882E-02 | -2.5734E-02 | 3.706E-02 | -1.3734E-02 | 0 |
| 9 | -1.3323 | -4.0908E-02 | -2.404E-02 | -4.7867E-02 | 7.1935E-02 | -3.5434E-02 | 5.657E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
