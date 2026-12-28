# Infrared lens, 4 elements, 1.84 mm, f/2

- lens: US10634873B2/embodiment-6
- source: US10634873B2
- example: Embodiment 6, TABLE-US-00020 in text.md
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
| 1 | 0.972 | 0.344 | 1.536 / 56.1 | element 1, asphere |
| 2 | 1.295 | 0.137 | air | asphere |
| 3 | infinity | 0.122 | air | stop |
| 4 | -4.092 | 0.745 | 1.535 / 56 | element 2, asphere |
| 5 | -0.948 | 0.236 | air | asphere |
| 6 | -0.313 | 0.37 | 1.535 / 56 | element 3, asphere |
| 7 | -0.692 | 0.03 | air | asphere |
| 8 | 0.715 | 0.969 | 1.535 / 56 | element 4, asphere |
| 9 | 2.82 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.508 / 64.2 |  |
| 11 | infinity | 0.127 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.61836 | 1.3739E-01 | 2.0678E-02 | 9.13E-01 | 0 | 0 | 0 |
| 2 | 4.0166 | -2.8248E-02 | 1.045E+00 | -8.5701E+00 | 0 | 0 | 0 |
| 4 | -9.7783 | -3.9856E-01 | -3.6645E+00 | 2.6609E+01 | -1.3357E+02 | 0 | 0 |
| 5 | 0.047583 | 9.209E-02 | -1.2572E+00 | -6.4258E-01 | 1.4704E+01 | -2.9577E+01 | 1.9416E+01 |
| 6 | -1.8931 | 4.3852E-01 | -9.1531E+00 | 3.4314E+01 | -5.1998E+01 | 3.7372E+01 | -1.0742E+01 |
| 7 | -1.0086 | 3.1018E-01 | -2.1623E+00 | 5.1394E+00 | -4.9759E+00 | 1.8651E+00 | 0 |
| 8 | -3.9034 | -1.0149E-01 | 1.5353E-01 | -1.3382E-01 | 6.1681E-02 | -1.4948E-02 | 0 |
| 9 | -0.84049 | -5.0401E-02 | -1.205E-01 | 1.9224E-01 | -1.3516E-01 | 4.1994E-02 | -5.0119E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.84 | mm | 0.00736 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.29 | mm | 0.0423 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.62 | mm | 0.013 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.54 | mm | 0.0123 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
