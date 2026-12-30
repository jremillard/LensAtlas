# Zoom lens for a digital camera, 5 elements, 7.2 to 20.9 mm, f/3.42 to 5.77

- lens: US6025961A/embodiment-5
- source: US6025961A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 20.9
- f_number: 3.42 to 5.77
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a small image sensor. Two groups: the first is negative, the second
positive; both move. 5 elements, 3 aspheric surfaces.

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

| position | focal length | F-number | d4 | d11 | d13 |
|---|---|---|---|---|---|
| 1 | 7.2 | 3.42 | 17.097 | 3 | 5.6541 |
| 2 | 12.3 | 4.29 | 8.531 | 8.031 | 5.6572 |
| 3 | 20.9 | 5.77 | 3.5 | 16.594 | 5.6465 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.91 | 1.501 | 1.78100 / 44.55 | element 1, asphere |
| 2 | 5.36 | 2.31 | air |  |
| 3 | 7.325 | 2.569 | 1.80518 / 25.46 | element 2 |
| 4 | 10.08 | d4 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | 5.327 | 4.423 | 1.48749 / 70.44 | element 3 |
| 7 | -27.754 | 0.992 | air |  |
| 8 | -28.91 | 2.022 | 1.84666 / 23.82 | element 4, asphere |
| 9 | 46.19 | 1.051 | air | asphere |
| 10 | 54.281 | 2.135 | 1.51823 / 58.96 | element 5 |
| 11 | -135.673 | d11 | air |  |
| 12 | infinity | 4 | 1.51680 / 64.20 | filter or cover plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.4565E-04 | 8.6451E-07 | 4.3653E-08 | -5.1589E-10 | -8.5722E-13 |
| 8 | 0 | -1.4326E-03 | -2.9125E-05 | -3.9276E-07 | -8.1955E-10 | -1.3919E-12 |
| 9 | 0 | -3.0763E-04 | 2.6092E-05 | 2.5298E-07 | 3.567E-10 | -1.737E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.059 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.1009 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 20.9 | mm | 0.1714 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 135.673 for the radius of surface 11. The minus sign is lost: with -135.673 the
  three printed focal lengths follow and the image stays in one place.
- The patent does not print the distance of the image. The last thickness is calculated: 5.654,
  5.657, 5.647 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
