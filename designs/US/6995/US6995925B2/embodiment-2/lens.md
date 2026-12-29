# Zoom lens, 5 elements, 5.18 to 14.4 mm, f/3.31 to 4.73

- lens: US6995925B2/embodiment-2
- source: US6995925B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.18 to 14.4
- f_number: 3.31 to 4.73
- half_field_deg: 33.9
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 5 elements and 4
aspheric surfaces. The focal length is 5.18 to 14.4 mm at f/3.31 to 4.73, with a half field of 33.9
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 5.18 | 3.31 | 33.9 | 26.01 | 0 |
| 2 | 14.4 | 4.73 | 12.9 | 3.67 | 9.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.26 | 1.51055 / 56.3 | element 1, asphere |
| 2 | 4.514 | 4.33 | air | asphere |
| 3 | 9.199 | 2.2 | 1.7343 / 28.3 | element 2 |
| 4 | 13.48 | d4 | air |  |
| 5 | infinity | 1.08 | air | stop |
| 6 | 6.714 | 2.7 | 1.51055 / 56.3 | element 3, asphere |
| 7 | -75.055 | 1.54 | air | asphere |
| 8 | infinity | 1.04 | 1.83932 / 37.1 | element 4 |
| 9 | 5.8 | 3.02 | 1.48914 / 70.4 | element 5 |
| 10 | -8.946 | d10 | air |  |
| 11 | infinity | 1.75 | 1.51872 / 64.2 |  |
| 12 | infinity | 12.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.33 | 4.221E-05 | -5.674E-07 | 2.4E-09 |
| 2 | -1.29 | 8.977E-04 | 1.153E-06 | 0 |
| 6 | 0.2 | -1.132E-04 | -7.875E-07 | -2.9E-08 |
| 7 | -3.9 | 5.822E-04 | 3.645E-06 | 2.8E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 14.4 | mm | 0.0576 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field,
  wavelength.
- Field: the plots of the patent are labelled up to these angles.
