# Wide-angle lens, 8 elements, 8.05 mm, f/4

- lens: US11150467B2/embodiment-3
- source: US11150467B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.05
- f_number: 4
- half_field_deg: 90.07
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same consisting of two lens units of −+ refractive powers having seven
lenses of −−++−+− refractive powers or eighth lenses of −−++−+−+ refractive powers". It has 8
elements and 2 aspheric surfaces. The focal length is 8.05 mm at f/4, with a half field of 90.07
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
- Half field: 90.07 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.043 | 2.2 | 1.755 / 52.32 | element 1 |
| 2 | 10.972 | 8.05 | air |  |
| 3 | 16.238 | 1.5 | 1.59282 / 68.63 | element 2 |
| 4 | 8.975 | 8.46 | air |  |
| 5 | -56.618 | 6.7 | 1.85025 / 30.05 | element 3 |
| 6 | -25.741 | 4 | air |  |
| 7 | infinity | 4 | air | stop |
| 8 | -36.732 | 6.16 | 1.4971 / 81.56 | element 4, asphere |
| 9 | -10.65 | 1.12 | air | asphere |
| 10 | 16.329 | 1.4 | 1.85025 / 30.05 | element 5 |
| 11 | 14.422 | 6.07 | 1.437 / 95.1 | element 6 |
| 12 | -13.895 | 0.24 | air |  |
| 13 | -12.74 | 1.1 | 2.0033 / 28.27 | element 7 |
| 14 | -50.712 | 0.25 | air |  |
| 15 | -625.576 | 2.25 | 1.437 / 95.1 | element 8 |
| 16 | -26.985 | 15.44 | air |  |
| 17 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 52.6909 | -5.71261E-05 | 4.12322E-07 | 0 |
| 9 | 1.08114 | 5.10417E-05 | 3.13406E-07 | 8.03706E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.05 | mm | 0.0322 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 16.93 | mm | 0.0677 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 11.4 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
