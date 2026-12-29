# Zoom lens, 5 elements, 39.2 to 117 mm, f/3.7 to 11.1

- lens: US5777800A/example-4
- source: US5777800A
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 117
- f_number: 3.7 to 11.1
- half_field_deg: 28.15 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 39.2 to 117 mm at f/3.7 to 11.1, with a half field of 28.15 to 10.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.2 | 3.7 | 28.15 | 17.47 | 8.045192 |
| 2 | 67.7 | 6.4 | 17.65 | 9.14 | 34.009735 |
| 3 | 117 | 11.1 | 10.5 | 4.3 | 78.970683 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 78.467 | 1.2 | air |  |
| 3 | 21.135 | 2 | 1.583 / 30 | element 2, asphere |
| 4 | 20.398 | 5.17 | air | asphere |
| 5 | 77.874 | 6 | 1.51633 / 64.1 | element 3 |
| 6 | -14.299 | d6 | air |  |
| 7 | -35.222 | 3.4 | 1.497 / 56 | element 4, asphere |
| 8 | -23.353 | 4.97 | air | asphere |
| 9 | -11.039 | 1.5 | 1.713 / 53.9 | element 5 |
| 10 | -39.63 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.91062 | -5.7532E-05 | -8.7331E-07 | -6.7835E-09 | 0 | 0 |
| 4 | 0.30423 | 1.2343E-05 | -5.7869E-07 | -2.8616E-09 | 0 | 0 |
| 7 | -0.93419 | 5.2532E-05 | 2.1826E-07 | -4.2841E-10 | -3.7412E-11 | 3.0056E-13 |
| 8 | 0.00041989 | -1.9871E-06 | 3.3377E-08 | -1.9432E-09 | -1.2764E-11 | -6.3404E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 67.7 | mm | 0.271 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34 | mm | 0.136 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 117 | mm | 0.468 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 79 | mm | 0.316 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the aperture stop is on the image side of the first lens group and moves
  with it, but prints no distance.
