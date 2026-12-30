# Zoom lens, 13 elements, 8.66 to 16.69 mm, f/4.07 to 5.71

- lens: US7738184B2/example-4
- source: US7738184B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.66 to 16.69
- f_number: 4.07 to 5.71
- half_field_deg: 52.96 to 33.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 13 elements and 6 aspheric surfaces. The focal length is 8.66 to 16.69 mm at
f/4.07 to 5.71, with a half field of 52.96 to 33.76 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d23 |
|---|---|---|---|---|---|---|
| 1 | 8.66 | 4.07 | 52.96 | 5.66 | 20.77 | 33.33196 |
| 2 | 12.01 | 4.82 | 42.68 | 5.66 | 10 | 40.594674 |
| 3 | 16.69 | 5.71 | 33.755 | 5.66 | 2.2 | 50.655337 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 325.73 | 3.2 | 1.583 / 59.4 | element 1, asphere |
| 2 | 11.63 | 10.9 | air | asphere |
| 3 | 140.43 | 2.8 | 1.5254 / 55.8 | element 2, asphere |
| 4 | 97.75 | d4 | air | asphere |
| 5 | infinity | 1.3 | 1.618 / 63.3 | element 3 |
| 6 | 20.28 | 3.4 | air |  |
| 7 | -70.55 | 1.2 | 1.618 / 63.3 | element 4 |
| 8 | 50.38 | 0.2 | air |  |
| 9 | 23.56 | 3.6 | 1.699 / 30.1 | element 5 |
| 10 | -277.89 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 16.68 | 3.5 | 1.6034 / 38 | element 6 |
| 13 | -20.93 | 1.2 | 1.4875 / 70.2 | element 7 |
| 14 | 239.15 | 0.4 | air |  |
| 15 | 26.91 | 2.7 | 1.4875 / 70.2 | element 8 |
| 16 | -19.28 | 1.2 | 1.883 / 40.8 | element 9 |
| 17 | 12.77 | 3.4 | 1.4875 / 70.2 | element 10 |
| 18 | -32.9 | 0.2 | air |  |
| 19 | 53.8 | 4.4 | 1.4875 / 70.2 | element 11 |
| 20 | -10.06 | 1 | 1.7859 / 44.2 | element 12 |
| 21 | 65.76 | 0.4 | air |  |
| 22 | 47.73 | 6.9 | 1.4964 / 81.5 | element 13, asphere |
| 23 | -11.64 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -22.229 | 7.172E-06 | -2.218E-09 | 5.137E-12 | 6.362E-16 | -4.101E-18 |
| 2 | -1.514 | 2.495E-08 | -3.004E-13 | -7.721E-10 | 3.694E-12 | -5.539E-15 |
| 3 | -2.521 | -3.026E-05 | 1.304E-07 | 9.276E-11 | -1.12E-12 | 0 |
| 4 | 72.86 | 4.864E-05 | 3.437E-07 | 4.11E-21 | 7.213E-12 | 0 |
| 22 | -16.668 | -9.744E-06 | 1.934E-08 | 4.733E-09 | -3.792E-11 | 0 |
| 23 | -0.461 | 3.035E-06 | -2.859E-08 | -4.364E-10 | 1.102E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.66 | mm | 0.0346 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 33.48 | mm | 0.134 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.85 | mm | 0.163 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 16.69 | mm | 0.0668 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.13 | mm | 0.205 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 33.332), `f_2`
  (calculated 11.9583), `bf_2` (calculated 40.5947), `f_3` (calculated 16.5427), `bf_3` (calculated
  50.6553). The sum of the printed spaces is also 0.33 mm longer than the printed total length, so
  one number of the table is probably misprinted; which one was not found.
- The program had taken the spaces for an object at 250 mm. They are now those for an object at
  infinity.
