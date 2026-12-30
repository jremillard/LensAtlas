# Zoom lens for a digital camera, 4 elements, 3.3 to 9.4 mm, f/3.49 to 5.8

- lens: US6025961A/embodiment-1
- source: US6025961A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3 to 9.4
- f_number: 3.49 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a small image sensor. Two groups: the first is negative, the second
positive; both move. 4 elements, 4 aspheric surfaces.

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
| 1 | 3.3 | 3.49 | 6.379 | 0.8 | 2.0001 |
| 2 | 5.5 | 4.3 | 2.624 | 2.937 | 2.0003 |
| 3 | 9.4 | 5.8 | 0.4 | 6.55 | 1.9995 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.963 | 0.4 | 1.62280 / 56.88 | element 1 |
| 2 | 1.935 | 1.089 | air |  |
| 3 | 14.624 | 1.756 | 1.84666 / 23.82 | element 2, asphere |
| 4 | 458.663 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 2.565 | 2.14 | 1.48749 / 70.44 | element 3 |
| 7 | -6.784 | 0.1 | air |  |
| 8 | -12.365 | 2.375 | 1.84666 / 23.82 | element 4, asphere |
| 9 | 54.65 | d9 | air | asphere |
| 10 | infinity | 4.2 | 1.54426 / 69.60 | filter or cover plate |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.9913E-03 | 8.4749E-04 | 3.6478E-04 | -1.6681E-04 | 5.0168E-05 |
| 4 | 0 | -4.1853E-03 | 2.4351E-03 | -1.6835E-03 | 5.1823E-04 | -4.9051E-05 |
| 8 | 0 | -8.7194E-03 | -1.1196E-03 | 8.0124E-04 | -4.1566E-04 | 3.9561E-05 |
| 9 | 0 | 4.5693E-03 | -6.4481E-03 | 9.2357E-03 | -5.0204E-03 | 1.0223E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3 | mm | 0.0271 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 5.5 | mm | 0.0451 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 9.4 | mm | 0.0771 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 12.365 for the radius of surface 8. The minus sign is lost: with -12.365 the
  three printed focal lengths follow and the image stays in one place.
- The focal lengths in the head of the table are rounded: the calculated ones are up to 0.8 percent
  off, in all embodiments alike.
- The patent does not print the distance of the image. The last thickness is calculated: 2.000,
  2.000, 2.000 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
