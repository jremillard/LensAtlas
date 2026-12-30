# Zoom lens for a digital camera, 8 elements, 5 to 15 mm, f/2.86 to 2.99

- lens: US6452729B2/example-3
- source: US6452729B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 15
- f_number: 2.86 to 2.99
- half_field_deg: 35.2 to 12.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a digital camera. 8 elements, 5 aspheric surfaces. A negative front
group, then groups that move in front of a small image sensor with a cover plate.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.86 | 35.2 | 12.025 | 1.539 | 1.867 | 1.2036 |
| 2 | 9.7 | 2.89 | 18.45 | 4.233 | 7.549 | 1.071 | 1.2069 |
| 3 | 15 | 2.99 | 12.15 | 1 | 13.23 | 0.7 | 1.2115 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.568 | 0.8 | 1.54072 / 47.22 | element 1 |
| 2 | 5.66 | 3.185 | air |  |
| 3 | -14.604 | 0.8 | 1.52200 / 52.20 | element 2, asphere |
| 4 | 15.524 | 0.977 | air | asphere |
| 5 | 15.491 | 1.5 | 1.84666 / 23.82 | element 3 |
| 6 | 111.102 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 12.131 | 1.741 | 1.75450 / 51.57 | element 4 |
| 9 | 584.092 | 0.1 | air |  |
| 10 | 6.314 | 2.408 | 1.75450 / 51.57 | element 5 |
| 11 | 24.913 | 0.391 | air |  |
| 12 | 34.532 | 0.8 | 1.84666 / 23.82 | element 6 |
| 13 | 4.307 | 0.932 | air |  |
| 14 | 4.479 | 2.833 | 1.52200 / 52.20 | element 7 |
| 15 | 9.931 | d15 | air | asphere |
| 16 | -50 | 1.8 | 1.75450 / 51.57 | element 8, asphere |
| 17 | -9.004 | d17 | air | asphere |
| 18 | infinity | 2 | 1.51680 / 64.20 | filter or cover plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 4.5929E-04 | -1.6445E-05 | 9.7268E-08 |
| 4 | 0 | 1.9952E-04 | -1.858E-05 | 1.3169E-07 |
| 15 | 0 | 2.3318E-03 | 5.3861E-05 | 8.0431E-06 |
| 16 | 0 | -1.066612E-03 | 1.0988E-05 | 7.3776E-07 |
| 17 | 0 | 5.7518E-05 | 2.5791E-06 | 7.5725E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.02 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 9.7 | mm | 0.0388 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints A4 of surface 16 ten times too large. With -0.1066612E-2 oblique points are
  sharp at all three positions, as printed their light spreads over several millimeters.
- The patent does not print the distance of the image. The last thickness is calculated: 1.204,
  1.207, 1.211 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
