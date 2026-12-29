# Zoom lens, 6 elements, 5.8 to 16.5 mm, f/2.6 to 5.1

- lens: US6781768B2/embodiment-1
- source: US6781768B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 16.5
- f_number: 2.6 to 5.1
- half_field_deg: 32.5 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom len system". It has 6 elements and 2
aspheric surfaces. The focal length is 5.8 to 16.5 mm at f/2.6 to 5.1, with a half field of 32.5 to
12 degrees. The table gives 3 positions.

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
| 1 | 5.8 | 2.6 | 32.5 | 15.95 | 2.8 | 0.001464 |
| 2 | 9 | 3.4 | 21.5 | 8.3 | 6.66 | 0.002063 |
| 3 | 16.5 | 5.1 | 12 | 2 | 15.69 | 0.011018 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.086 | 1 | 1.6968 / 55.5 | element 1 |
| 2 | 6.1 | 3.43 | air |  |
| 3 | 200 | 2 | 1.58547 / 29.9 | element 2, asphere |
| 4 | -20.591 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 16.376 | 2.83 | 1.6516 / 58.5 | element 3 |
| 7 | -16.376 | 0.2 | air |  |
| 8 | 5.763 | 3.07 | 1.48749 / 70.2 | element 4 |
| 9 | -8.055 | 2.56 | 1.64769 / 33.8 | element 5 |
| 10 | 4 | d10 | air |  |
| 11 | 13.054 | 2.5 | 1.6968 / 55.5 | element 6 |
| 12 | -29.643 | 2.5 | air |  |
| 13 | infinity | 2.4 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -5.53674E-05 | -2.36255E-06 | 3.24404E-07 |
| 4 | 0 | -3.58435E-04 | 7.12456E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.08 | mm | 0.0163 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 9 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.08 | mm | 0.0163 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 16.5 | mm | 0.066 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.08 | mm | 0.0163 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.7 mm in front of surface 5 of the patent. It has its own row here,
  surface 5, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d4, is 0.7 mm shorter than printed.
