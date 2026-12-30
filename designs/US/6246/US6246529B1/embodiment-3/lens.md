# Zoom lens, 11 elements, 20.6 to 34 mm, f/4

- lens: US6246529B1/embodiment-3
- source: US6246529B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20.6 to 34
- f_number: 4
- half_field_deg: 47.8 to 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle zoom lens system". It
has 11 elements and 2 aspheric surfaces. The focal length is 20.6 to 34 mm at f/4, with a half field
of 47.8 to 32.6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d10 | d20 |
|---|---|---|---|---|---|---|
| 1 | 20.6 | 4 | 47.8 | 13.769 | 9.115 | 37.921949 |
| 2 | 34 | 4 | 32.6 | 1.214 | 1.4 | 54.873531 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.836 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 18.615 | 7.023 | air |  |
| 3 | 78.317 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 22.563 | 0.28 | 1.53256 / 45.9 | element 3 |
| 5 | 18 | 9.124 | air | asphere |
| 6 | 36.637 | 3.542 | 1.84666 / 23.8 | element 4 |
| 7 | 85.443 | d7 | air |  |
| 8 | 57.322 | 3.941 | 1.51742 / 52.4 | element 5 |
| 9 | -22.964 | 1.5 | 1.804 / 46.6 | element 6 |
| 10 | -63.439 | d10 | air |  |
| 11 | infinity | 1.652 | air | stop in the patent, stop |
| 12 | 775.294 | 2.795 | 1.60323 / 42.3 | 11 in the patent, element 7 |
| 13 | -31.022 | 0.3 | air | 12 in the patent |
| 14 | 26.81 | 4.705 | 1.48749 / 70.2 | 13 in the patent, element 8 |
| 15 | -24.77 | 1.5 | 1.834 / 37.2 | 14 in the patent, element 9 |
| 16 | 202.919 | 11.111 | air | 15 in the patent |
| 17 | 52.016 | 1.5 | 1.84666 / 23.8 | 16 in the patent, element 10 |
| 18 | 23.807 | 1.57 | air | 17 in the patent |
| 19 | -245.653 | 3.283 | 1.58913 / 61.2 | 18 in the patent, element 11 |
| 20 | -23.366 | d20 | air | 19 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | -9.901E-06 | -1.641E-08 | -6.366E-11 |
| 20 | 0 | 3.449E-06 | -2.773E-09 | -1.103E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.92 | mm | 0.152 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.88 | mm | 0.22 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric term A4 of the last surface is printed as -0.3449E-5. The picture is sharp at both
  positions only with the plus sign, eight times better than as printed. The sister Embodiment 5
  also has a plus there.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
