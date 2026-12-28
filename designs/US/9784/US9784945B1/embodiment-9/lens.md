# Infrared lens, 4 elements, 2.67 mm, f/2.4

- lens: US9784945B1/embodiment-9
- source: US9784945B1
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.67
- f_number: 2.4
- half_field_deg: 55
- wavelength_um: 0.855
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 2.67 mm at f/2.4, with a half field of 55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.855 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.784 | 0.361 | 1.505 / 56.5 | element 1, asphere |
| 2 | 2.687 | 1.624 | air | asphere |
| 3 | infinity | -0.003 | air | stop |
| 4 | 4.106 | 0.88 | 1.505 / 56.5 | element 2, asphere |
| 5 | -2.576 | 0.891 | air | asphere |
| 6 | -14.522 | 0.381 | 1.631 / 21.4 | element 3, asphere |
| 7 | -3.473 | 0.847 | air | asphere |
| 8 | 2.88 | 0.669 | 1.619 / 23.5 | element 4, asphere |
| 9 | 1.987 | 0.515 | air | asphere |
| 10 | infinity | 0.515 | 1.51 / 64.2 |  |
| 11 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 14.719 | 1.7011E-01 | -9.587E-02 | 4.7431E-02 | -1.5726E-02 | 2.6518E-03 | -1.7633E-04 |
| 2 | 0.88049 | 2.2489E-01 | -4.1515E-02 | -3.13E-02 | 8.2942E-02 | -4.617E-02 | 6.1023E-03 |
| 4 | -35.473 | 3.3659E-02 | -5.936E-02 | -3.733E-02 | 1.2144E-01 | -1.4767E-01 | 3.6411E-02 |
| 5 | 3.7296 | 1.6977E-03 | -1.782E-02 | 1.8878E-02 | -2.3758E-02 | 1.3256E-02 | -3.294E-03 |
| 6 | 77.59 | 2.1931E-03 | -1.329E-02 | -2.0045E-03 | 3.8561E-03 | -1.7587E-03 | 3.0152E-04 |
| 7 | -1.0436 | -8.1103E-03 | 5.583E-03 | -5.995E-03 | 2.6738E-03 | 5.5679E-04 | -2.5467E-04 |
| 8 | -1.069 | -9.4425E-02 | 9.8673E-03 | -1.2385E-02 | 7.5539E-03 | -1.5817E-03 | 1.115E-04 |
| 9 | -0.4925 | -7.5909E-02 | 1.2564E-03 | 2.9182E-03 | -9.3643E-04 | 1.2524E-04 | -6.7578E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.67 | mm | 0.0107 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.53 | mm | 0.0442 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.28 | mm | 0.0262 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.14 | mm | 0.0571 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.51 | mm | 0.116 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
