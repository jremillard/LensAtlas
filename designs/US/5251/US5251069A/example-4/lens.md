# Miniature camera lens, 2 elements, 6.01 mm, f/2

- lens: US5251069A/example-4
- source: US5251069A
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.01
- f_number: 2
- half_field_deg: not given
- magnification: -0.02
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Asahi Kogaku Kogyo K.K. from the patent "Imaging lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 6.01 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 308.773 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.338 | 5.77 | 1.55 / 55 | element 1, asphere |
| 2 | 12.011 | 0.5 | air | asphere |
| 3 | 3.027 | 1 | 1.55 / 55 | element 2, asphere |
| 4 | 2.648 | 0.5 | air | asphere |
| 5 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 6 | infinity | 0.25047 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.731898 | 1.57031E-03 | 3.83063E-05 | 0 | 0 |
| 2 | -1.25657 | -1.46472E-02 | 2.74962E-03 | 0 | 0 |
| 3 | -0.970902 | -6.82295E-02 | 1.48957E-02 | -3.58825E-04 | -4.09921E-04 |
| 4 | -8.5578 | -1.54062E-03 | -8.29566E-03 | 2.44783E-03 | -2.28862E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.024 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.02, like the distance of the image.
