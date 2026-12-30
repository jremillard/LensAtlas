# Zoom lens, 6 elements, 36.01 to 68.99 mm, f/3.9

- lens: US5418647A/example-7
- source: US5418647A
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.01 to 68.99
- f_number: 3.9 to 7.4
- half_field_deg: 30.55 to 17.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens for use in a lens shutter
camera". It has 6 elements and 3 aspheric surfaces. The focal length is 36.01 to 68.99 mm at f/3.9,
with a half field of 30.55 to 17.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 36.01 | 3.9 | 30.55 | 11.33 | 11.011929 |
| 2 | 50.09 | not given | not given | 7.43 | 23.788887 |
| 3 | 68.99 | 7.4 | 17.35 | 4.7 | 40.922198 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50 | 1.5 | 1.583 / 30 | element 1, asphere |
| 2 | -251.018 | 1.5 | air |  |
| 3 | -12.236 | 1.5 | 1.583 / 30 | element 2, asphere |
| 4 | -11.911 | 3 | air |  |
| 5 | 34.631 | 0.8 | 1.62004 / 36.3 | element 3 |
| 6 | 15.016 | 3 | 1.48749 / 70.2 | element 4 |
| 7 | -13.879 | d7 | air |  |
| 8 | -43.87 | 2.86 | 1.583 / 30 | element 5, asphere |
| 9 | -24.496 | 4.45 | air |  |
| 10 | -9.671 | 1.2 | 1.713 / 53.9 | element 6 |
| 11 | -52.563 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 6.2716 | -1.7642E-04 | 2.4266E-07 | 0 |
| 3 | 0.81811 | 9.3811E-05 | -4.8503E-07 | 0 |
| 8 | 0 | 7.899E-05 | 1.0881E-07 | 7.2483E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.01 | mm | 0.144 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 50.09 | mm | 0.2 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 68.99 | mm | 0.276 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is behind the first lens group. It does not say how far.
