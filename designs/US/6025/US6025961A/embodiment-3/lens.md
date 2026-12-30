# Zoom lens for a digital camera, 4 elements, 3.3 to 9.4 mm, f/2.03 to 2.9

- lens: US6025961A/embodiment-3
- source: US6025961A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3 to 9.4
- f_number: 2.03 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a small image sensor. Two groups: the first is negative, the second
positive; both move. 4 elements, 6 aspheric surfaces.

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

| position | focal length | F-number | d4 | d9 | d11 |
|---|---|---|---|---|---|
| 1 | 3.3 | 2.03 | 13.73 | 0.8 | 2.309 |
| 2 | 5.5 | 2.35 | 5.359 | 2.54 | 2.3089 |
| 3 | 9.4 | 2.9 | 0.4 | 5.481 | 2.3093 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.424 | 0.4 | 1.62280 / 56.88 | element 1, asphere |
| 2 | 3.727 | 1.82 | air |  |
| 3 | 9.469 | 3.022 | 1.84666 / 23.82 | element 2, asphere |
| 4 | 17.105 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 4.25 | 4.512 | 1.48749 / 70.44 | element 3, asphere |
| 7 | -4.499 | 0.156 | air |  |
| 8 | -9.278 | 2.361 | 1.84666 / 23.82 | element 4, asphere |
| 9 | -37.289 | d9 | air | asphere |
| 10 | infinity | 4.2 | 1.54426 / 69.60 | filter or cover plate |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.6304E-03 | -6.9685E-05 | 1.7269E-06 | 0 | 0 |
| 3 | 0 | -1.0366E-03 | 7.2273E-05 | -6.3612E-06 | 1.1953E-06 | -5.3481E-08 |
| 4 | 0 | -1.2695E-03 | 5.7868E-05 | -1.3107E-05 | 2.2643E-06 | -1.4283E-07 |
| 6 | 0 | -1.0435E-03 | -1.4792E-04 | 1.4927E-05 | -2.8654E-06 | 0 |
| 8 | 0 | -2.7963E-03 | -4.6537E-04 | 1.9649E-04 | -3.4003E-05 | 2.4924E-06 |
| 9 | 0 | 5.5843E-04 | -1.1082E-03 | 6.1307E-04 | -1.3271E-04 | 1.1115E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3 | mm | 0.0271 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 5.5 | mm | 0.0451 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 9.4 | mm | 0.0771 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 37.289 for the radius of surface 9. The minus sign is lost: with -37.289 the
  three printed focal lengths follow and the image stays in one place.
- The focal lengths in the head of the table are rounded: the calculated ones are up to 0.8 percent
  off, in all embodiments alike.
- The patent does not print the distance of the image. The last thickness is calculated: 2.309,
  2.309, 2.309 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
