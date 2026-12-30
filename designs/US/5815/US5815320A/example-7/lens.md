# Zoom lens, 9 elements, 39.32 to 106.37 mm, f/3.87 to 8.29

- lens: US5815320A/example-7
- source: US5815320A
- example: Example 7 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.32 to 106.37
- f_number: 3.87 to 8.29
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 1 aspheric
surface. The focal length is 39.32 to 106.37 mm at f/3.87 to 8.29. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d5 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39.32 | 3.87 | 0.8 | 3.45 | 12.91 | 6.875947 |
| 2 | 62.96 | not given | 3.7 | 6.88 | 5.9 | 24.33649 |
| 3 | 106.37 | 8.29 | 4.87 | 13 | 0.77 | 54.68286 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.078 | 2.51 | 1.48749 / 70.2 | element 1 |
| 2 | 87.432 | d2 | air |  |
| 3 | 72.989 | 1 | 1.80518 / 25.4 | element 2 |
| 4 | 28.479 | 3 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -13.896 | 0.8 | 1.48749 / 70.2 | element 3 |
| 7 | 44.683 | 0.3 | air |  |
| 8 | 21.066 | 2.08 | 1.80518 / 25.4 | element 4 |
| 9 | -165.61 | 1.99 | air |  |
| 10 | 23.57 | 1 | 1.84666 / 23.8 | element 5 |
| 11 | 10.341 | 5.41 | 1.58313 / 59.4 | element 6 |
| 12 | -21.866 | d12 | air | asphere |
| 13 | -21.457 | 2.7 | 1.80518 / 25.4 | element 7 |
| 14 | -16.53 | 0.15 | air |  |
| 15 | -23.887 | 1.3 | 1.6968 / 55.5 | element 8 |
| 16 | -173.494 | 3.34 | air |  |
| 17 | -21.396 | 1.5 | 1.6968 / 55.5 | element 9 |
| 18 | -90.563 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 6.18066E-05 | 1.71741E-07 | -2.05821E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.32 | mm | 0.157 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 62.96 | mm | 0.252 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 106.37 | mm | 0.425 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces are called D4, D7 and D14 in the text; they are D2, D5 and D12.
- At 106 mm the picture is sharp in the middle only (spot 0.5 mm at 16 mm picture height, other
  examples 0.1 mm). The place of the stop at this position, 13.00 in front of surface 6, may be
  misprinted; the focal lengths do not depend on it.
- The heading (36.11 to 101.58, 2ω = 61.9° to 24°) is that of example 6. The focal lengths are those
  over the variable spaces, which follow from the table. The F-numbers are printed in this heading
  only and may belong to example 6 too; its field is left out, because it belongs to 36.11 to
  101.58 mm.
- D7 is printed "0.3Q" and R14 "-16.53b"; read as 0.30 and -16.53.
- The table was read by an AI from the text of the patent and traced before it was taken.
