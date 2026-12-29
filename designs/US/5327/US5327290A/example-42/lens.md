# Zoom lens, 4 elements, 29 to 49 mm, f/4.1 to 7

- lens: US5327290A/example-42
- source: US5327290A
- example: Example 42, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 49
- f_number: 4.1 to 7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 2 aspheric surfaces. The focal length is 29 to 49 mm at f/4.1 to 7. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 29 | 4.1 | not given | 11.017 | 6.496594 |
| 2 | 37.7 | 5.4 | not given | 7.276 | 15.533711 |
| 3 | 49 | 7 | not given | 4.4 | 27.274175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.159 | 2.9 | 1.84666 / 23.82 | element 1 |
| 2 | -652.307 | 2 | air | asphere |
| 3 | 891.035 | 5.8 | 1.5168 / 64.2 | element 2 |
| 4 | -9.071 | d4 | air |  |
| 5 | -113.778 | 2.8 | 1.4914 / 57.82 | element 3, asphere |
| 6 | -186.823 | 6.4 | air |  |
| 7 | -9.703 | 1.1 | 1.744 / 44.93 | element 4 |
| 8 | -23.039 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.64216 | 2.5393E-04 | -4.0986E-07 | 1.6116E-07 |
| 5 | -3.2234 | 9.5134E-05 | 1.8063E-07 | 4.4677E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 42 in text.md |
| f_2 | focal length | position 2 | 37.7 | mm | 0.151 | printed | lens table of Example 42 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | lens table of Example 42 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
