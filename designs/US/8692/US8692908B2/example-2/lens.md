# Zoom lens, 10 elements, 4.05 to 121.47 mm, f/1.85 to 4.09

- lens: US8692908B2/example-2
- source: US8692908B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.05 to 121.47
- f_number: 1.85 to 4.09
- half_field_deg: 29.05 to 1.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image-pickup apparatus and a zoom lens for
the image-pickup apparatus, with distortion correction". It has 10 elements and 2 aspheric surfaces.
The focal length is 4.05 to 121.47 mm at f/1.85 to 4.09, with a half field of 29.05 to 1.05 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.05 | 1.85 | 29.05 | 1.18 | 32.91 | 11.39 | 7.88022 |
| 2 | 33.88 | 2.41 | 3.8 | 25.8 | 8.29 | 4.95 | 14.32 |
| 3 | 121.47 | 4.09 | 1.05 | 31.96 | 2.14 | 15.64 | 3.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.29921 | 1.57895 | 1.84666 / 23.9 | element 1 |
| 2 | 32.03515 | 7.75476 | 1.6968 / 55.5 | element 2 |
| 3 | -432.069 | 0.33553 | air |  |
| 4 | 31.55042 | 4.1306 | 1.83481 / 42.7 | element 3 |
| 5 | 79.2039 | d5 | air |  |
| 6 | 42.30873 | 0.98684 | 1.883 / 40.8 | element 4 |
| 7 | 7.9474 | 2.63145 | air |  |
| 8 | -32.9449 | 0.98684 | 1.804 / 46.6 | element 5 |
| 9 | 9.42246 | 1.79096 | air |  |
| 10 | 12.65834 | 2.35823 | 1.92286 / 18.9 | element 6 |
| 11 | 35.86117 | d11 | air |  |
| 12 | infinity | 2.05931 | air | stop |
| 13 | 15.86489 | 4.33576 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -44.5237 | 0.70142 | air | asphere |
| 15 | 18.04706 | 1.08553 | 1.84666 / 23.9 | element 8 |
| 16 | 12.22853 | d16 | air |  |
| 17 | 26.23259 | 5.35382 | 1.65844 / 50.9 | element 9 |
| 18 | -8.31712 | 0.98684 | 1.84666 / 23.9 | element 10 |
| 19 | -16.9369 | d19 | air |  |
| 20 | infinity | 5.985 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 |
|---|---|---|---|---|
| 13 | 0.46472 | -1.02406E-08 | 1.11769E-08 | -3.81049E-10 |
| 14 | -57.9269 | 6.5282E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.05 | mm | 0.0162 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 33.88 | mm | 0.136 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 121.47 | mm | 0.486 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space called D20 in the table of distances is the one after surface 19: it is 7.88 in the wide
  position, the printed D19, and only then the focus stays at rest. The thickness of the glass plate
  behind it (index 1.514) is not printed. The plate is left out; the last thickness is the paraxial
  focus without it.
- The terms B', C' and D' are taken as the powers 5, 7 and 9 of r; the equation is only a picture in
  the text. Surface 14: the patent prints B' = -6.52820E-06. Only with the plus sign the rays focus
  at the wide position, so the minus sign is taken for a misprint.
