# Zoom lens for a digital camera, 6 elements, 7.2 to 20.9 mm, f/3.77 to 5.77

- lens: US6025961A/embodiment-12
- source: US6025961A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 20.9
- f_number: 3.77 to 5.77
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a small image sensor. Two groups: the first is negative, the second
positive; both move. 6 elements, 1 aspheric surface.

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

| position | focal length | F-number | d4 | d13 | d15 |
|---|---|---|---|---|---|
| 1 | 7.2 | 3.77 | 22.155 | 3 | 9.5631 |
| 2 | 12.3 | 4.51 | 10.403 | 8.839 | 9.5552 |
| 3 | 20.9 | 5.77 | 3.5 | 18.777 | 9.5339 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.65 | 1.62 | 1.76743 / 49.48 | element 1, asphere |
| 2 | 5.978 | 2.9 | air |  |
| 3 | 8.244 | 2.28 | 1.80518 / 25.46 | element 2 |
| 4 | 11.187 | d4 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | 21.5 | 2 | 1.51823 / 58.96 | element 3 |
| 7 | -27.935 | 0.2 | air |  |
| 8 | 8.671 | 1.979 | 1.74400 / 44.90 | element 4 |
| 9 | 24.168 | 1.259 | air |  |
| 10 | -61.259 | 2.86 | 1.84666 / 23.83 | element 5 |
| 11 | 7.069 | 1.75 | air |  |
| 12 | 14.998 | 2.44 | 1.58144 / 40.89 | element 6 |
| 13 | -11.904 | d13 | air |  |
| 14 | infinity | 4 | 1.51680 / 64.20 | filter or cover plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.4615E-04 | 2.8983E-07 | 2.1769E-08 | -3.6943E-10 | 2.7015E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.059 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.1009 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 20.9 | mm | 0.1714 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the image. The last thickness is calculated: 9.563,
  9.555, 9.534 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
