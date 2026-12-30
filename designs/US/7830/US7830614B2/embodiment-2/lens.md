# Zoom lens, 7 elements, 5 to 20 mm, f/2.6 to 6.1

- lens: US7830614B2/embodiment-2
- source: US7830614B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 20
- f_number: 2.6 to 6.1
- half_field_deg: 42 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
that uses the same". It has 7 elements and 6 aspheric surfaces. The focal length is 5 to 20 mm at
f/2.6 to 6.1, with a half field of 42 to 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 6, at the distance s6 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | s6 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.6 | 42 | 16.46 | 15.86 | 4.43 | 2.42 | 0.5876 |
| 2 | 9.8 | 3.7 | 22.9 | 6.98 | 6.38 | 10.28 | 2.08 | 0.589728 |
| 3 | 20 | 6.1 | 11.5 | 1.93 | 1.33 | 21.75 | 1.4 | 0.59484 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.746 | 0.7 | 1.83481 / 42.7 | element 1 |
| 2 | 7.228 | 3.25 | air |  |
| 3 | 122.138 | 0.8 | 1.52538 / 56.3 | element 2, asphere |
| 4 | 17.567 | 0.1 | air | asphere |
| 5 | 20.355 | 1.4 | 1.92286 / 18.9 | element 3 |
| 6 | 153.831 | d6 | air |  |
| 7 | 7.612 | 2.1 | 1.48749 / 70.2 | element 4, asphere |
| 8 | -14.548 | 0.1 | air | asphere |
| 9 | 5.034 | 1.8 | 1.757 / 47.8 | element 5 |
| 10 | -9.244 | 0.9 | 1.8061 / 33.3 | element 6 |
| 11 | 3.347 | d11 | air |  |
| 12 | 23.098 | 2 | 1.54358 / 55.7 | element 7, asphere |
| 13 | -15.713 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.51 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -1.2427E-03 | 4.7297E-05 | -5.9826E-07 | 0 |
| 4 | -1 | -1.3841E-03 | 5.1363E-05 | -8.0877E-07 | 1.2108E-09 |
| 7 | -1 | 3.3563E-05 | 1.044E-05 | -1.8565E-06 | 0 |
| 8 | -1 | 9.5556E-05 | 8.9799E-06 | -2.1914E-06 | 0 |
| 12 | -1 | -1.1761E-04 | 5.3847E-05 | -1.9107E-06 | 3.9014E-08 |
| 13 | -1 | 2.6787E-04 | 2.0924E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.01 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts it 0.6 mm in front of surface 7, so s6 is d6 less 0.6.
- **Corrected misprint:** the patent prints the term A10 = 0.39014E-7 at surface 8. It belongs to
  surface 12: there the picture at the long end is sharp to the edge (0.02 mm instead of 0.4 mm),
  and embodiments 3 and 6 have such a term at surface 12 too.
