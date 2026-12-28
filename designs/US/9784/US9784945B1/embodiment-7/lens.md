# Infrared lens, 4 elements, 1.58 mm, f/2.3

- lens: US9784945B1/embodiment-7
- source: US9784945B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.58
- f_number: 2.3
- half_field_deg: 52
- wavelength_um: 0.855
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.58 mm at f/2.3, with a half field of 52 degrees.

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
- Half field: 52.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.511 | 0.55 | 1.537 / 55.9 | element 1, asphere |
| 2 | 5.506 | 0.948 | air | asphere |
| 3 | infinity | 0.103 | air | stop |
| 4 | 2.352 | 0.796 | 1.537 / 55.9 | element 2, asphere |
| 5 | -1.052 | 0.1 | air | asphere |
| 6 | -1.411 | 0.25 | 1.619 / 23.3 | element 3, asphere |
| 7 | -3.393 | 0.1 | air | asphere |
| 8 | 0.876 | 0.306 | 1.537 / 55.9 | element 4, asphere |
| 9 | 1.129 | 0.3 | air | asphere |
| 10 | infinity | 0.7 | 1.51 / 64.2 |  |
| 11 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -90 | 1.9632E-01 | -9.4357E-02 | 6.5137E-02 | -4.3074E-02 | 2.8272E-02 | -9.2573E-03 |
| 2 | -19.992 | 2.7969E-01 | 5.4624E-01 | -2.6041E+00 | 5.5304E+00 | -5.3632E+00 | 1.8413E+00 |
| 4 | -74.928 | 4.5468E-01 | -4.1859E+00 | 2.5038E+01 | -1.239E+02 | 3.0586E+02 | -2.7197E+02 |
| 5 | 0.24317 | 1.0791E+00 | -6.6209E+00 | 1.1171E+01 | 2.6644E+00 | -3.0023E+01 | 2.5053E+01 |
| 6 | 0.099652 | 2.645E+00 | -1.2062E+01 | 2.6499E+01 | -3.5783E+01 | 3.0144E+01 | -1.1454E+01 |
| 7 | 10.411 | 1.1907E+00 | -4.1044E+00 | 6.9366E+00 | -6.5758E+00 | 3.6651E+00 | -8.7593E-01 |
| 8 | -3.0275 | -1.354E-01 | -7.2669E-01 | 1.4313E+00 | -1.9692E+00 | 1.556E+00 | -5.1143E-01 |
| 9 | -0.43559 | -9.5302E-02 | -6.3134E-01 | 9.1597E-01 | -7.0986E-01 | 2.8841E-01 | -5.1069E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.58 | mm | 0.00632 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.77 | mm | 0.0942 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.47 | mm | 0.0118 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.13 | mm | 0.041 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
