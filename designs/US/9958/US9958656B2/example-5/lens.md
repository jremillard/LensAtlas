# Wide-angle lens, 15 elements, 7.14 mm, f/2.88

- lens: US9958656B2/example-5
- source: US9958656B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.14
- f_number: 2.88
- half_field_deg: 57.55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 15 elements and 7 aspheric surfaces. The focal length is 7.14 mm at f/2.88, with a
half field of 57.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.7 | 2.7 | 1.72916 / 54.68 | element 1 |
| 2 | 20.15 | 4.1 | air |  |
| 3 | 14.942 | 3 | 1.8061 / 40.88 | element 2, asphere |
| 4 | 8.2 | 10.91 | air | asphere |
| 5 | -227.722 | 1.15 | 1.437 / 95.1 | element 3 |
| 6 | 15.631 | 4.26 | air |  |
| 7 | 19.849 | 2.5 | 1.90366 / 31.32 | element 4 |
| 8 | 27.152 | 13.83 | air |  |
| 9 | 29.117 | 3.9 | 1.59201 / 67.02 | element 5, asphere |
| 10 | 210.15 | 10.9 | air | asphere |
| 11 | infinity | 1.3 | air | stop |
| 12 | -35 | 0.7 | 1.90366 / 31.32 | element 6 |
| 13 | 737.351 | 0.7 | air |  |
| 14 | 72.356 | 2.58 | 1.8081 / 22.76 | element 7 |
| 15 | -21.327 | 0.1 | air |  |
| 16 | -26.277 | 0.7 | 2.00069 / 25.46 | element 8 |
| 17 | -159.667 | 7.52 | air |  |
| 18 | 16.485 | 3.07 | 1.497 / 81.61 | element 9, asphere |
| 19 | 85.137 | 0.56 | air | asphere |
| 20 | 21.018 | 0.88 | 1.804 / 46.58 | element 10 |
| 21 | 11.64 | 7.6 | 1.437 / 95.1 | element 11 |
| 22 | -469.436 | 1.64 | air |  |
| 23 | 19.119 | 5.65 | 1.437 / 95.1 | element 12 |
| 24 | -23.719 | 0.16 | air |  |
| 25 | -91.441 | 0.85 | 1.762 / 40.1 | element 13 |
| 26 | 16.671 | 4.89 | 1.437 / 95.1 | element 14 |
| 27 | -25.734 | 1 | 1.6935 / 53.18 | element 15 |
| 28 | -48.831 | 14.64 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.87 | -4.22008E-05 | 1.06985E-08 | 1.45621E-10 | -2.92798E-13 | 8.89833E-17 |
| 4 | -0.993 | -9.9146E-06 | -1.95061E-07 | 4.81517E-10 | 1.77213E-12 | -1.1735E-14 |
| 9 | 0 | 7.27856E-05 | 2.56753E-07 | 3.06925E-09 | 2.16181E-11 | 0 |
| 10 | 0 | 8.86512E-05 | 4.4181E-07 | 2.62029E-09 | 7.10308E-11 | 0 |
| 18 | 0 | 1.48528E-05 | 1.33867E-07 | -4.05494E-09 | 8.36545E-11 | 0 |
| 19 | 0 | 5.16313E-05 | 3.27973E-07 | -8.59119E-09 | 1.30893E-10 | 0 |
| 28 | 0 | 7.70411E-05 | 2.71596E-07 | 1.75599E-09 | -1.87686E-11 | 1.80787E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.0286 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 57.55 deg | 10.2 | mm | 0.204 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
