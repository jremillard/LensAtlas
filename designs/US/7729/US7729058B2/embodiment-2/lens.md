# Zoom lens, 6 elements, 7 to 20.2 mm, f/2.85 to 4.61

- lens: US7729058B2/embodiment-2
- source: US7729058B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 20.2
- f_number: 2.85 to 4.61
- half_field_deg: 34.52 to 12.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 6 elements and 3 aspheric surfaces. The focal length is 7 to 20.2
mm at f/2.85 to 4.61, with a half field of 34.52 to 12.75 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 7 | 2.85 | 34.52 | 16.8 | 4.51 | 4.54 |
| 2 | 11.86 | 3.51 | 21.225 | 6.71 | 5.26 | 7.56 |
| 3 | 20.2 | 4.61 | 12.75 | 0.5 | 6.05 | 13.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.375 | 0.9 | 1.8061 / 40.92 | element 1 |
| 2 | 5.749 | 2.08 | air | asphere |
| 3 | 9.939 | 2 | 2.00069 / 25.46 | element 2 |
| 4 | 19.633 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 6.733 | 2 | 1.58913 / 61.28 | element 3, asphere |
| 7 | -20.821 | 0.1 | air | asphere |
| 8 | 5.168 | 1.7 | 1.497 / 81.54 | element 4 |
| 9 | 7.903 | 0.5 | 2.00069 / 25.46 | element 5 |
| 10 | 3.793 | d10 | air |  |
| 11 | 21.078 | 1.7 | 1.52542 / 55.78 | element 6 |
| 12 | -42.921 | d12 | air |  |
| 13 | infinity | 0.86 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.352 | -1.27821E-04 | 3.81118E-07 | -1.53718E-07 | -3.01038E-10 |
| 6 | -0.663 | -2.8295E-04 | -1.04899E-06 | -1.26909E-06 | 0 |
| 7 | -0.563 | -3.61449E-05 | -1.05788E-05 | -5.36698E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.028 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 11.86 | mm | 0.0474 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 20.2 | mm | 0.0808 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
