# Wide-angle lens, 7 elements, 8.1 mm, f/4

- lens: US11150467B2/embodiment-1
- source: US11150467B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.1
- f_number: 4
- half_field_deg: 90.84
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same consisting of two lens units of −+ refractive powers having seven
lenses of −−++−+− refractive powers or eighth lenses of −−++−+−+ refractive powers". It has 7
elements and 2 aspheric surfaces. The focal length is 8.1 mm at f/4, with a half field of 90.84
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.855 | 2.2 | 1.76385 / 48.49 | element 1 |
| 2 | 11.031 | 8 | air |  |
| 3 | 13.33 | 1.5 | 1.53775 / 74.7 | element 2 |
| 4 | 8.15 | 7.29 | air |  |
| 5 | -48.351 | 6.58 | 1.85025 / 30.05 | element 3 |
| 6 | -26.933 | 4 | air |  |
| 7 | infinity | 4 | air | stop |
| 8 | -38.065 | 5.26 | 1.4971 / 81.56 | element 4, asphere |
| 9 | -9.535 | 1.12 | air | asphere |
| 10 | 12.869 | 1.5 | 1.85025 / 30.05 | element 5 |
| 11 | 9.695 | 9.98 | 1.437 / 95.1 | element 6 |
| 12 | -12.615 | 1.5 | 2.0509 / 26.94 | element 7 |
| 13 | -38.769 | 11.72 | air |  |
| 14 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 62.4411 | -1.54425E-04 | -3.30729E-06 | 0 |
| 9 | 0.925963 | 4.6588E-05 | -1.63395E-08 | 4.39179E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.21 | mm | 0.0528 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 11.5 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
