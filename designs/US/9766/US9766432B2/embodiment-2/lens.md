# Miniature camera lens, 3 elements, 2.057 mm, f/2.2

- lens: US9766432B2/embodiment-2
- source: US9766432B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.057
- f_number: 2.2
- half_field_deg: 40.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.057 mm at
f/2.2, with a half field of 40.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 800 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.555 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.256364 | 0.512 | 1.535 / 56.07 | element 1, stop, asphere |
| 2 | -3.896796 | 0.257 | air | asphere |
| 3 | -0.849689 | 0.348 | 1.642 / 22.455 | element 2, asphere |
| 4 | -1.622565 | 0.225 | air | asphere |
| 5 | 0.855066 | 0.596 | 1.535 / 56.07 | element 3, asphere |
| 6 | 0.988683 | 0.184 | air | asphere |
| 7 | infinity | 0.21 | 1.515 / 64.135 |  |
| 8 | infinity | 0.485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.8543668 | -1.85237E-01 | 6.648515E+00 | -2.085146E+02 | 3.454832E+03 | -3.462627E+04 | 2.134099E+05 | -7.912456E+05 |
| 2 | -50 | -6.743225E-01 | -1.248606E+00 | 3.963763E+01 | -5.793885E+02 | 4.669191E+03 | -2.262385E+04 | 6.583015E+04 |
| 3 | 0.8361153 | -6.017233E-01 | 4.9256E+00 | -3.374586E+00 | -1.793678E+02 | 2.527606E+03 | -1.516711E+04 | 4.850963E+04 |
| 4 | -96.06588 | -3.943839E+00 | 3.223536E+01 | -2.143038E+02 | 1.083792E+03 | -3.769143E+03 | 8.777716E+03 | -1.303191E+04 |
| 5 | -9.566282 | -4.207809E-01 | 3.728905E-01 | 8.867358E-03 | 1.812797E-01 | -1.551975E+00 | 2.576755E+00 | -1.935997E+00 |
| 6 | -0.7570904 | -7.299115E-01 | 6.310904E-01 | -1.196737E-01 | -7.013291E-01 | 1.125515E+00 | -8.686918E-01 | 3.745895E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.618173E+06 | -1.402923E+06 |
| 2 | -1.060853E+05 | 7.247224E+04 |
| 3 | -8.162442E+04 | 5.742924E+04 |
| 4 | 1.109631E+04 | -4.116041E+03 |
| 5 | 7.046488E-01 | -1.009718E-01 |
| 6 | -8.589537E-02 | 8.140552E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.057 | mm | 0.00823 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.835 | mm | 0.0147 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.346 | mm | 0.0268 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.614 | mm | 0.0369 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
