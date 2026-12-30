# Zoom lens, 10 elements, 36 to 102 mm, f/2.9 to 6.8

- lens: US5270866A/example-14
- source: US5270866A
- example: Example 14 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 2.9 to 6.8
- half_field_deg: 30.85 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements and 3
aspheric surfaces. The focal length is 36 to 102 mm at f/2.9 to 6.8, with a half field of 30.85 to
12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent also gives a term in r² (A2) for some surfaces, which changes the focal length: it
  counts in all focal lengths.
- The patent marks the even terms with A, B, C and the odd ones (r³, r⁵, r⁷ and r⁹) with A', B', C',
  D' (examples 7 to 14), or with a and b (examples 15 to 17). The formula itself is only a picture
  in the text; this order gives the printed focal lengths.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36 | 2.9 | 30.85 | 18.83 | 8.92 | 15.39753 |
| 2 | 64 | not given | not given | 5.24 | 5.16 | 34.5054 |
| 3 | 102 | 6.8 | 12.05 | 0.38 | 1.05 | 63.95731 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -66.84 | 2.2 | 1.80518 / 25.4 | element 1 |
| 2 | -42.68 | 1 | air |  |
| 3 | -49.553 | 1.1 | 1.883 / 40.8 | element 2 |
| 4 | 26.923 | 0.15 | air |  |
| 5 | 20.655 | 3.6 | 1.68893 / 31.1 | element 3, asphere |
| 6 | 101.425 | d6 | air |  |
| 7 | 72.649 | 2.8 | 1.48749 / 70.2 | element 4 |
| 8 | -31.394 | 0.15 | air |  |
| 9 | 15.395 | 3.6 | 1.66672 / 48.3 | element 5 |
| 10 | -1169.65 | 1 | 1.92286 / 21.3 | element 6 |
| 11 | 54.093 | 1.8 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | -32.304 | 1.22 | 1.7552 / 27.5 | element 7 |
| 14 | 20.991 | 1.35 | air |  |
| 15 | 58.071 | 2.59 | 1.68893 / 31.1 | element 8 |
| 16 | -20.716 | d16 | air | asphere |
| 17 | -33.059 | 3.16 | 1.68893 / 31.1 | element 9 |
| 18 | -17.339 | 2.91 | air | asphere |
| 19 | -12.746 | 1.1 | 1.72916 / 54.7 | element 10 |
| 20 | -70.756 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.505E-05 | 5.09E-08 | -8.986E-10 | 2.451E-12 |
| 16 | 0 | 1.408E-05 | 1.007E-08 | -1.436E-09 | 1.749E-11 |
| 18 | 0 | -2.344E-05 | 2.38E-07 | -2.749E-09 | 1.088E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.918 | printed | Example 14 in text.md |
| f_2 | focal length | position 2 | 64 | mm | 0.918 | printed | Example 14 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.918 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number is printed "1:29"; the point is lost, 2.9 is meant.
- The table gives 36.24, 64.23 and 101.16 for the focal lengths (printed: 36, 64 and 102). The
  printed ratios f1/fT = 0.576, f3/fT = 0.391 and length/fT = 0.738 fit the table with fT = 101.2,
  so the lens table is right and 102 is a rounded number.
- The table was read by an AI from the text of the patent and traced before it was taken.
