# Zoom lens, 6 elements, 6 to 17.2 mm, f/2.7 to 5

- lens: US6917476B2/embodiment-1
- source: US6917476B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 17.2
- f_number: 2.7 to 5
- half_field_deg: 31.1 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 6 to 17.2 mm at f/2.7 to 5, with a half field of 31.1 to 11.6
degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 6 | 2.7 | 31.1 | 20.28 | 2.5 | 0.001485 |
| 2 | 9 | 3.3 | 21.4 | 11.3 | 5.62 | 0.003694 |
| 3 | 17.2 | 5 | 11.6 | 2.75 | 14.15 | 0.004021 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.464 | 0.8 | 1.83481 / 42.7 | element 1 |
| 2 | 8.401 | 2.11 | air |  |
| 3 | 23.276 | 2.7 | 1.82529 / 24.2 | element 2, asphere |
| 4 | -344.546 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 14.019 | 1.97 | 1.72916 / 54.7 | element 3 |
| 7 | -24.443 | 0.1 | air |  |
| 8 | 5.308 | 2.83 | 1.48749 / 70.2 | element 4 |
| 9 | -9.64 | 1.8 | 1.64769 / 33.8 | element 5 |
| 10 | 3.699 | d10 | air |  |
| 11 | 17.793 | 2.5 | 1.6968 / 55.5 | element 6 |
| 12 | -18.179 | 3.2 | air |  |
| 13 | infinity | 2.01 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -9.5196E-05 | 1.5E-06 | 6.3042E-08 |
| 4 | 0 | -2.3511E-04 | 2.9362E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 9 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 17.2 | mm | 0.0688 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.7 mm in front of surface 5 of the patent. It has its own row here,
  surface 5, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d4, is 0.7 mm shorter than printed.
