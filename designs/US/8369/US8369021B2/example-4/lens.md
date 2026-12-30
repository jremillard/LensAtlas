# Zoom lens, 9 elements, 5.1 to 14.65 mm, f/3.74 to 5.92

- lens: US8369021B2/example-4
- source: US8369021B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 14.65
- f_number: 3.74 to 5.92
- half_field_deg: 35.75 to 13.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped
therewith, and method for zooming zoom lens system". It has 9 elements and 3 aspheric surfaces. The
focal length is 5.1 to 14.65 mm at f/3.74 to 5.92, with a half field of 35.75 to 13.35 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.74 | 35.75 | 10.90199 | 2.75644 | 4.00009 |
| 2 | 8.65 | 4.24 | 22.05 | 4.67628 | 6.47321 | 4.000252 |
| 3 | 14.65 | 5.92 | 13.35 | 1.01321 | 12.75508 | 4.000721 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.0022 | 0.8 | 1.85135 / 40.1 | element 1 |
| 2 | 4.0283 | 3.4 | air | asphere |
| 3 | -45.7285 | 0.8 | 1.618 / 63.4 | element 2 |
| 4 | 20.6681 | 0.5 | air |  |
| 5 | 9.926 | 1.2 | 1.84666 / 23.8 | element 3 |
| 6 | 22.9745 | d6 | air |  |
| 7 | 6.5277 | 1.5 | 1.49782 / 82.6 | element 4 |
| 8 | -19.6947 | 0.8 | 1.8061 / 40.4 | element 5 |
| 9 | -20.5648 | 1.547 | air | asphere |
| 10 | infinity | 0.5 | air | stop |
| 11 | 16.3915 | 2.5792 | 1.603 / 65.5 | element 6 |
| 12 | -5.4283 | 0.5892 | 1.84666 / 23.8 | element 7 |
| 13 | -9.9873 | 0.6159 | air |  |
| 14 | 2365.688 | 0.3437 | 1.6968 / 55.5 | element 8 |
| 15 | 8.5478 | d15 | air | asphere |
| 16 | -37.3779 | 0.63 | 1.48749 / 70.5 | element 9 |
| 17 | -31.0641 | 1 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5486 | 4.4029E-04 | 3.1891E-05 | -9.0692E-07 | 7.1345E-08 |
| 9 | -1.8519 | 3.3705E-04 | -4.9252E-06 | 5.6338E-06 | -6.2792E-07 |
| 15 | 0.2569 | 1.2343E-03 | -8.9317E-05 | 4.9433E-05 | -5.6502E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.65 | mm | 0.0346 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 14.65 | mm | 0.0586 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
