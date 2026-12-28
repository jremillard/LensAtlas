# Infrared lens, 4 elements, 4.99 mm, f/2.27

- lens: US9791666B2/embodiment-5
- source: US9791666B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.99
- f_number: 2.27
- half_field_deg: 14.2
- wavelength_um: 0.83
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.99 mm at f/2.27, with a half field of 14.2 degrees.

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
- Half field: 14.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.383 | 0.86 | 1.528 / 55.7 | element 1, asphere |
| 2 | -11.614 | -0.064 | air | asphere |
| 3 | infinity | 0.138 | air | stop |
| 4 | 19.151 | 0.23 | 1.621 / 23.5 | element 2, asphere |
| 5 | 2.193 | 1.804 | air | asphere |
| 6 | -2.443 | 0.25 | 1.621 / 23.5 | element 3, asphere |
| 7 | -1.48 | 0.072 | air | asphere |
| 8 | -1.183 | 0.297 | 1.537 / 55.9 | element 4, asphere |
| 9 | -5.54 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.51 / 64.2 |  |
| 11 | infinity | 0.325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.9677 | 1.7705E-01 | -1.4818E-01 | 2.0438E-01 | -2.3004E-01 | 1.394E-01 | -4.1041E-02 |
| 2 | -28.163 | -3.5031E-02 | 2.9858E-01 | -6.3033E-01 | 5.2057E-01 | -1.8652E-01 | 1.7669E-02 |
| 4 | -34.19 | 8.798E-02 | 1.6431E-01 | 7.4241E-02 | -1.0771E+00 | 1.4644E+00 | -5.8924E-01 |
| 5 | 1.0795 | 2.2163E-01 | -6.7621E-01 | 4.1464E+00 | -1.0912E+01 | 1.3721E+01 | -6.3813E+00 |
| 6 | -12.761 | -2.5834E-01 | 2.8842E-01 | -1.2994E+00 | 8.6391E-01 | 9.4413E-01 | -7.7764E-01 |
| 7 | -4.4131 | 3.5897E-01 | -2.3278E-01 | -1.754E+00 | 2.8685E+00 | -1.3865E+00 | 1.6032E-01 |
| 8 | -0.87313 | 9.5515E-01 | -1.6531E+00 | 1.067E+00 | 2.4991E-01 | -4.8928E-01 | 1.3124E-01 |
| 9 | 14.364 | 2.0316E-01 | -8.2414E-01 | 1.3437E+00 | -1.1589E+00 | 5.1786E-01 | -9.1326E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.99 | mm | 0.02 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.01 | mm | 0.0321 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.5 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.87 | mm | 0.023 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
