# Zoom lens for a digital camera, 6 elements, 3.3 to 9.4 mm, f/2.1 to 2.9

- lens: US6025961A/embodiment-2
- source: US6025961A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3 to 9.4
- f_number: 2.1 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a small image sensor. Two groups: the first is negative, the second
positive; both move. 6 elements, 4 aspheric surfaces.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d15 |
|---|---|---|---|---|---|
| 1 | 3.3 | 2.1 | 15.193 | 0.8 | 2.0013 |
| 2 | 5.5 | 2.39 | 5.903 | 2.613 | 2.0013 |
| 3 | 9.4 | 2.9 | 0.4 | 5.677 | 2.0021 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.49 | 0.5 | 1.62280 / 56.88 | element 1 |
| 2 | 4.576 | 1.259 | air |  |
| 3 | 9.683 | 0.4 | 1.75450 / 51.57 | element 2 |
| 4 | 4.382 | 1.234 | air |  |
| 5 | 14.281 | 2.431 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 59.441 | d6 | air | asphere |
| 7 | infinity | 0.4 | air | stop |
| 8 | 6.06 | 1.552 | 1.48749 / 70.44 | element 4 |
| 9 | 16.99 | 0.1 | air |  |
| 10 | 5.33 | 4.192 | 1.48749 / 70.44 | element 5 |
| 11 | -4.88 | 0.176 | air |  |
| 12 | -4.207 | 2.363 | 1.84666 / 23.82 | element 6, asphere |
| 13 | -8.306 | d13 | air | asphere |
| 14 | infinity | 4.2 | 1.54426 / 69.60 | filter or cover plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -2.616E-04 | 4.689E-05 | -7.1229E-06 | 8.5206E-07 | -2.6007E-08 |
| 6 | 0 | -1.3287E-03 | 9.3286E-05 | -2.3576E-05 | 2.4749E-06 | -9.9213E-08 |
| 12 | 0 | -6.2363E-04 | -5.1179E-04 | 4.2847E-04 | -1.0578E-04 | 9.4595E-06 |
| 13 | 0 | 1.5534E-03 | -9.6434E-04 | 5.7132E-04 | -1.3168E-04 | 1.1264E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3 | mm | 0.0271 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 5.5 | mm | 0.0451 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 9.4 | mm | 0.0771 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 0.11264E-5 for A12 of surface 13. It is 0.11264E-4, as in embodiment 4: with it
  the blur on the axis at full aperture falls from 1.1 mm to less than 0.01 mm.
- The focal lengths in the head of the table are rounded: the calculated ones are up to 0.8 percent
  off, in all embodiments alike.
- The patent does not print the distance of the image. The last thickness is calculated: 2.001,
  2.001, 2.002 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
