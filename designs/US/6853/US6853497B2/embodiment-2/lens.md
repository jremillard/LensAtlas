# Zoom lens, 12 elements, 18.5 to 33.99 mm, f/4.3 to 5.8

- lens: US6853497B2/embodiment-2
- source: US6853497B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 33.99
- f_number: 4.3 to 5.8
- half_field_deg: 50.8 to 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 12 elements
and one aspheric surface. The focal length is 18.5 to 33.99 mm at f/4.3 to 5.8, with a half field of
50.8 to 33.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d24 |
|---|---|---|---|---|---|---|
| 1 | 18.5 | 4.3 | 50.8 | 18.4 | 8.41 | 37.012859 |
| 2 | 24.16 | 4.9 | 43.3 | 9.27 | 5.14 | 45.191434 |
| 3 | 33.99 | 5.8 | 33.4 | 1.4 | 1.4 | 58.769782 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.781 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 15.57 | 9.25 | air |  |
| 3 | 113.619 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 23.859 | 2.55 | air |  |
| 5 | 32.745 | 2.2 | 1.52538 / 56.3 | element 3 |
| 6 | 22.632 | 2.95 | air | asphere |
| 7 | 86.327 | 3.8 | 1.78472 / 25.7 | element 4 |
| 8 | -85.217 | d8 | air |  |
| 9 | 24.077 | 3.87 | 1.53172 / 48.9 | element 5 |
| 10 | -25.767 | 1.5 | 1.834 / 37.2 | element 6 |
| 11 | -545.179 | d11 | air |  |
| 12 | infinity | 1.7 | air | stop |
| 13 | 59.104 | 2.49 | 1.51742 / 52.4 | element 7 |
| 14 | -32.967 | 0.1 | air |  |
| 15 | 30.948 | 2.16 | 1.51742 / 52.4 | element 8 |
| 16 | 265.45 | 1.04 | air |  |
| 17 | -29.872 | 1.5 | 1.744 / 44.8 | element 9 |
| 18 | -120.776 | 8.22 | air |  |
| 19 | 479.675 | 1.5 | 1.84666 / 23.8 | element 10 |
| 20 | 27.054 | 1.67 | air |  |
| 21 | -229.357 | 3.04 | 1.51633 / 64.1 | element 11 |
| 22 | -25.994 | 0.1 | air |  |
| 23 | 164.353 | 3 | 1.51633 / 64.1 | element 12 |
| 24 | -48.886 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1 | -3.7647E-05 | -2.7292E-08 | -1.1154E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37 | mm | 0.148 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 24.16 | mm | 0.0966 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.17 | mm | 0.181 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 33.99 | mm | 0.136 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.74 | mm | 0.235 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 1.7 mm in front of surface 12 of the patent. It has its own row here,
  surface 12, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d11, is 1.7 mm shorter than printed.
