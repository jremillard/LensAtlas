# Zoom lens, 11 elements, 38.5 to 160 mm, f/4.6 to 11.2

- lens: US6661584B2/example-4
- source: US6661584B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.5 to 160
- f_number: 4.6 to 11.2
- half_field_deg: 29.3 to 7.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the zoom lens".
It has 11 elements and one aspheric surface. The focal length is 38.5 to 160 mm at f/4.6 to 11.2,
with a half field of 29.3 to 7.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 38.5 | 4.6 | 29.3 | 0.91 | 4.76 | 14.31 | 7.422344 |
| 2 | 63.1 | not given | not given | 4.49 | 5.06 | 8.84 | 23.708183 |
| 3 | 160 | 11.2 | 7.7 | 11.14 | 5.47 | 2.33 | 81.921377 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.129 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | -29.836 | 0.2 | air |  |
| 3 | 36.545 | 2.6 | 1.48749 / 70.2 | element 2 |
| 4 | -32.427 | d4 | air |  |
| 5 | -27.549 | 1 | 1.772499 / 49.6 | element 3 |
| 6 | 79.016 | 0.89 | air |  |
| 7 | 250.253 | 1.74 | 1.805181 / 25.4 | element 4 |
| 8 | -26.52 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -12.424 | 0.8 | 1.834 / 37.2 | element 5 |
| 11 | -21.309 | 1.54 | air |  |
| 12 | -46.289 | 2.7 | 1.48749 / 70.2 | element 6 |
| 13 | -17.12 | 0.33 | air |  |
| 14 | 51.781 | 0.9 | 1.84666 / 23.9 | element 7 |
| 15 | 21.66 | 3.56 | 1.583126 / 59.4 | element 8 |
| 16 | -21.769 | d16 | air | asphere |
| 17 | -41.533 | 2.8 | 1.84666 / 23.9 | element 9 |
| 18 | -18.999 | 0.51 | air |  |
| 19 | -20.655 | 1.3 | 1.772499 / 49.6 | element 10 |
| 20 | 1124.867 | 3.97 | air |  |
| 21 | -18.565 | 1.45 | 1.772499 / 49.6 | element 11 |
| 22 | -119.556 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | 1.06972E-05 | 1.66586E-07 | -4.32087E-09 | 5.2437E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.5 | mm | 0.154 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 63.1 | mm | 0.252 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 160 | mm | 0.64 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
