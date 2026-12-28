# Infrared lens, 4 elements, 5.65 mm, f/2.43

- lens: US9383556B2/embodiment-4
- source: US9383556B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.65
- f_number: 2.43
- half_field_deg: 29.8
- wavelength_um: 0.83
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system, imaging device
and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length is 5.65 mm at
f/2.43, with a half field of 29.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.83 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.757 | 0.768 | 1.537 / 55.9 | element 1, asphere |
| 2 | 5.9 | 0.247 | air | asphere |
| 3 | infinity | 0.664 | air | stop |
| 4 | -1.532 | 0.6 | 1.621 / 23.5 | element 2, asphere |
| 5 | -1.589 | 0.396 | air | asphere |
| 6 | -1.551 | 0.664 | 1.621 / 23.5 | element 3, asphere |
| 7 | -1.478 | 1.256 | air | asphere |
| 8 | -0.953 | 0.691 | 1.537 / 55.9 | element 4, asphere |
| 9 | -1.327 | 0.4 | air | asphere |
| 10 | infinity | 0.5 | 1.51 / 64.2 |  |
| 11 | infinity | 0.572 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.62641 | 2.1219E-02 | -3.6621E-03 | 2.8181E-02 | -3.6776E-02 | 2.5003E-02 | -6.5841E-03 | 0 |
| 2 | -27.565 | 2.5621E-02 | -2.1874E-02 | 3.3196E-02 | -2.9557E-02 | 7.169E-03 | 0 | 0 |
| 4 | 0.60598 | 6.0224E-02 | 8.43E-02 | -1.474E-01 | 1.4768E-01 | -5.4535E-02 | 0 | 0 |
| 5 | -9.1344 | -1.2591E-01 | 3.019E-01 | -3.3297E-01 | 2.136E-01 | -7.165E-02 | 1.0231E-02 | 0 |
| 6 | -0.50431 | 1.5703E-01 | -1.208E-01 | 9.4269E-02 | -7.1832E-02 | 2.832E-02 | -3.673E-03 | 0 |
| 7 | -6.0418 | -1.413E-01 | 1.3703E-01 | -1.3142E-01 | 8.994E-02 | -4.0846E-02 | 1.0539E-02 | -1.1132E-03 |
| 8 | -2.2109 | -6.2925E-03 | -1.6125E-02 | 1.2052E-02 | -2.9833E-03 | 3.3701E-04 | -1.4639E-05 | 0 |
| 9 | -2.6897 | -6.7682E-06 | -1.0318E-02 | 4.0339E-03 | -8.089E-04 | 1.1232E-04 | -1.2426E-05 | 7.3372E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.65 | mm | 0.0226 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.37 | mm | 0.035 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 22.75 | mm | 0.182 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.28 | mm | 0.0902 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.67 | mm | 0.141 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
