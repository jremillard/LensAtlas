# Wide-angle lens, 8 elements, 2.757 mm, f/2.4

- lens: US11829005B2/embodiment-2
- source: US11829005B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.757
- f_number: 2.4
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Wide-angle lens,
imaging module and camera including eight lenses of −−+−++−+ refractive powers". It has 8 elements
and 6 aspheric surfaces. The focal length is 2.757 mm at f/2.4, with a half field of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.698062 | 0.6 | 1.713 / 53.87 | element 1 |
| 2 | 3.149247 | 1.805832 | air |  |
| 3 | 4.729328 | 0.5 | 1.808 / 40.92 | element 2, asphere |
| 4 | 2.12346 | 1.511239 | air | asphere |
| 5 | 29.4562 | 1.39503 | 1.911 / 35.26 | element 3 |
| 6 | -4.267443 | 0.5 | 1.607 / 56.66 | element 4 |
| 7 | -14.060062 | 0.8 | air |  |
| 8 | infinity | 0.6 | air | stop in the patent, stop |
| 9 | 9.095274 | 1.311782 | 1.774 / 49.6 | 8 in the patent, element 5, asphere |
| 10 | -8.748841 | 0.1 | air | 9 in the patent, asphere |
| 11 | 17.619924 | 1.758061 | 1.593 / 68.53 | 10 in the patent, element 6 |
| 12 | -3.03321 | 0.5 | 1.785 / 25.72 | 11 in the patent, element 7 |
| 13 | 13.527142 | 0.989673 | air | 12 in the patent |
| 14 | 4.848865 | 2.128383 | 1.497 / 81.52 | 13 in the patent, element 8, asphere |
| 15 | -13.188461 | 0.3 | air | 14 in the patent, asphere |
| 16 | infinity | 0.5 | 1.517 / 64.2 | 15 in the patent |
| 17 | infinity | 2.699818 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.461678 | -1.973816E-03 | -1.092328E-03 | 1.300557E-04 | -5.286833E-06 | 2.903912E-20 |
| 4 | -0.76878 | 3.904268E-03 | -2.233602E-03 | 2.748518E-04 | -1.757353E-05 | 3.147059E-22 |
| 9 | 6.197226 | 4.309783E-03 | 7.059398E-04 | 1.057363E-04 | -8.207393E-06 | -3.81563E-22 |
| 10 | -47.876973 | -5.137853E-03 | 3.275222E-03 | -4.620961E-04 | 9.393574E-05 | -1.182229E-21 |
| 14 | -0.73631 | -2.797389E-03 | 1.474756E-04 | -7.219679E-06 | -1.748435E-07 | 5.586896E-20 |
| 15 | 1.668835 | 2.458659E-03 | -6.260831E-05 | -1.485496E-06 | -2.451171E-07 | 2.566115E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.757 | mm | 0.011 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
