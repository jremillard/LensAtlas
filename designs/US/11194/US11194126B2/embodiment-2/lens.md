# Infrared lens, 5 elements, 1.71 mm, f/1.49

- lens: US11194126B2/embodiment-2
- source: US11194126B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.71
- f_number: 1.49
- half_field_deg: 57.4
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5
elements and 10 aspheric surfaces. The focal length is 1.71 mm at f/1.49, with a half field of 57.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.675 | 0.71 | 1.536 / 56.1 | element 1, asphere |
| 2 | -65.86 | 0.762 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 4.185 | 1.079 | 1.641 / 19.5 | element 2, asphere |
| 5 | -1.419 | 0.02 | air | asphere |
| 6 | 4.748 | 0.254 | 1.641 / 19.5 | element 3, asphere |
| 7 | 1.421 | 0.494 | air | asphere |
| 8 | 42.287 | 1.041 | 1.641 / 19.5 | element 4, asphere |
| 9 | -0.782 | 0.02 | air | asphere |
| 10 | 1.156 | 0.251 | 1.641 / 19.5 | element 5, asphere |
| 11 | 0.489 | 0.7 | air | asphere |
| 12 | infinity | 0.11 | 1.508 / 64.2 |  |
| 13 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -21.444 | 6.5464E-02 | -1.7888E-02 | 3.2814E-03 | 6.2937E-05 | -1.4662E-04 | 1.5981E-05 | 0 |
| 2 | 89.558 | 2.6641E-01 | -1.0545E-01 | 2.7165E-02 | 9.6735E-02 | -6.8008E-02 | 1.4039E-02 | 0 |
| 4 | 11.103 | -1.7039E-02 | 9.7114E-03 | -1.0667E-01 | 0 | 0 | 0 | 0 |
| 5 | -0.24865 | 1.1763E-01 | -1.1928E-01 | 5.4843E-02 | -2.7342E-02 | 0 | 0 | 0 |
| 6 | 13.938 | -3.8444E-01 | 4.7481E-01 | -6.0527E-01 | 4.2177E-01 | -1.0775E-01 | 0 | 0 |
| 7 | -4.8792 | -3.6324E-01 | 6.9313E-01 | -9.8433E-01 | 8.5609E-01 | -4.0653E-01 | 8.5622E-02 | 0 |
| 8 | -45.05 | 1.0305E-02 | 4.1107E-02 | -3.4763E-02 | 1.5007E-02 | -6.3796E-03 | 1.2144E-03 | 0 |
| 9 | -6.4806 | -1.4755E-01 | 1.2643E-01 | -2.4505E-02 | 1.7328E-03 | -4.0879E-03 | 1.8055E-03 | -2.2314E-04 |
| 10 | -1.717 | -4.4551E-01 | 3.8466E-01 | -2.1159E-01 | 7.1142E-02 | -1.4481E-02 | 1.6699E-03 | -8.3591E-05 |
| 11 | -3.514 | -1.7804E-01 | 1.2132E-01 | -5.6221E-02 | 1.3023E-02 | -8.7583E-04 | -1.8488E-04 | 2.7433E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.71 | mm | 0.00684 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.22 | mm | 0.0418 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.26 | mm | 0.0261 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.21 | mm | 0.00968 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.55 | mm | 0.0124 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
