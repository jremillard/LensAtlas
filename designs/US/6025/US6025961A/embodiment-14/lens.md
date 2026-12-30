# Zoom lens, 4 elements, 3.3 to 9.9 mm, f/2.19 to 4

- lens: US6025961A/embodiment-14
- source: US6025961A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3 to 9.9
- f_number: 2.19 to 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having two lens units". It has 4
elements and 5 aspheric surfaces. The focal length is 3.3 to 9.9 mm at f/2.19 to 4. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 3.3 | 2.19 | not given | 6.652 | 1.5 | 3.637809 |
| 2 | 5.7 | 2.85 | not given | 2.938 | 4.543 | 3.637657 |
| 3 | 9.9 | 4 | not given | 0.8 | 9.798 | 3.637585 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1438.89 | 1.5 | 1.7725 / 49.77 | element 1, asphere |
| 2 | 2.887 | 1.78 | air |  |
| 3 | 6.354 | 1.84 | 1.84666 / 23.82 | element 2, asphere |
| 4 | 9.57 | d4 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 3.701 | 4.83 | 1.58913 / 61.11 | element 3, asphere |
| 7 | -4.91 | 0.65 | 1.84666 / 23.82 | element 4 |
| 8 | -11.836 | d8 | air | asphere |
| 9 | infinity | 2.85 | 1.54426 / 69.6 |  |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.8118E-03 | -1.3005E-04 | 0 | 0 |
| 3 | 0 | -3.3947E-03 | 1.0681E-04 | 9.7935E-05 | -9.4246E-06 |
| 4 | 0 | -4.1942E-03 | 3.7617E-04 | 0 | 0 |
| 6 | 0 | -1.5431E-03 | 3.1837E-05 | -2.4072E-06 | -4.2801E-07 |
| 8 | 0 | 3.0909E-03 | 4.8021E-04 | -8.2337E-05 | 1.631E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3 | mm | 0.051 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 5.7 | mm | 0.051 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 9.9 | mm | 0.051 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
