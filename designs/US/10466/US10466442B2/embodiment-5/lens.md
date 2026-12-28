# Infrared lens, 4 elements, 3.11 mm, f/2.27

- lens: US10466442B2/embodiment-5
- source: US10466442B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.11
- f_number: 2.27
- half_field_deg: 10.1
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection device,
detecting module and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.11 mm at f/2.27, with a half field of 10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 690 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.017 | air | stop |
| 2 | infinity | 0.299 | 1.451 / 67.8 |  |
| 3 | infinity | 0.017 | air |  |
| 4 | infinity | 0.38 | 1.508 / 64.2 |  |
| 5 | infinity | 0.092 | air |  |
| 6 | 1.038 | 0.767 | 1.535 / 56 | element 1, asphere |
| 7 | -1.696 | 0.194 | air | asphere |
| 8 | -1.211 | 0.288 | 1.634 / 20.4 | element 2, asphere |
| 9 | 1.396 | 0.223 | air | asphere |
| 10 | 0.526 | 0.288 | 1.634 / 20.4 | element 3, asphere |
| 11 | 0.461 | 0.584 | air | asphere |
| 12 | -2.922 | 0.532 | 1.634 / 20.4 | element 4, asphere |
| 13 | -0.91 | 0.23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.78861 | 5.3901E-02 | 1.1808E-02 | 0 | 0 | 0 |
| 7 | -25.415 | 2.1431E-01 | -2.1991E-01 | 1.3024E-01 | 0 | 0 |
| 8 | -22.941 | 5.6531E-01 | -6.2335E-01 | 6.4813E-01 | 0 | 0 |
| 9 | 1.9982 | -8.4112E-01 | 3.927E+00 | -1.0189E+01 | 1.3926E+01 | 0 |
| 10 | -3.2627 | -2.3848E-01 | -6.7927E+00 | 1.8259E+01 | -2.2727E+01 | 0 |
| 11 | -0.33468 | -1.6531E+00 | -6.5937E+00 | 3.5244E+01 | -6.8566E+01 | 0 |
| 12 | -52.473 | -2.2213E-01 | 5.5467E-01 | -3.6144E-01 | 5.262E+00 | -7.0839E+00 |
| 13 | -4.3942 | -7.1851E-01 | 8.9082E-01 | -1.8097E+00 | 2.5076E+00 | -6.6706E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.0124 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.33 | mm | 0.0106 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -0.98 | mm | 0.00784 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.23 | mm | 0.0658 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.89 | mm | 0.0151 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
