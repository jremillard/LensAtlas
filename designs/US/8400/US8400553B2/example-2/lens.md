# Optical disc lens or collimator, 4 elements, 3.73 mm, f/2.8

- lens: US8400553B2/example-2
- source: US8400553B2
- example: Example 2, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Panasonic Corporation from the patent "Image pickup lens and
image pickup device using the same". It has 4 elements and 8 aspheric surfaces. The focal length is
3.73 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.5261 | 1.067 | 1.5311 / 55.8 | element 1, asphere |
| 2 | -2.0367 | 0.098 | air | asphere |
| 3 | 170.3 | 0.566 | 1.607 / 27.5 | element 2, asphere |
| 4 | 1.8725 | 0.572 | air | asphere |
| 5 | -6.9959 | 0.928 | 1.5311 / 55.8 | element 3, asphere |
| 6 | -1.2773 | 0.098 | air | asphere |
| 7 | 3.0277 | 0.718 | 1.5311 / 55.8 | element 4, asphere |
| 8 | 1.0489 | 0.873 | air | asphere |
| 9 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.033454 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.341349 | -2.007021E-02 | -1.106055E-02 | -1.689879E-02 | -6.50242E-03 | 2.140298E-02 |
| 2 | -1.16049 | 1.682378E-02 | -4.383945E-02 | 3.964886E-02 | -1.395177E-02 | -1.142177E-02 |
| 3 | 0 | -4.114429E-02 | 1.786467E-02 | 2.697927E-02 | -1.414375E-02 | -3.818521E-03 |
| 4 | -4.744118 | 4.082183E-03 | 3.758854E-03 | 5.057272E-03 | 1.194627E-04 | -1.128436E-03 |
| 5 | -79.06663 | 4.251624E-02 | -1.457058E-02 | 3.185188E-03 | -2.189525E-04 | 5.645028E-06 |
| 6 | -4.018732 | -2.968394E-02 | 1.986753E-02 | -5.355328E-03 | 2.209976E-03 | -3.55511E-04 |
| 7 | -3.511554 | -7.74555E-02 | 1.323251E-02 | -5.785716E-05 | -1.231717E-04 | 5.863425E-06 |
| 8 | -4.292538 | -4.398945E-02 | 9.289002E-03 | -1.866142E-03 | 2.012559E-04 | -8.588492E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
