# Zoom lens, 3 elements, 31.742 to 57.367 mm, f/5.8 to 10.5

- lens: US5995298A/embodiment-2
- source: US5995298A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.742 to 57.367
- f_number: 5.8 to 10.5
- half_field_deg: 34.3 to 20.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 3 elements and one
aspheric surface. The focal length is 31.742 to 57.367 mm at f/5.8 to 10.5, with a half field of
34.3 to 20.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.5 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 31.742 | 5.8 | 34.3 | 13.428 | 13.326806 |
| 2 | 39.985 | 7.3 | 28.4 | 10 | 23.919993 |
| 3 | 57.367 | 10.5 | 20.65 | 6 | 46.259491 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.898 | 2.6 | 1.58364 / 30.3 | element 1, asphere |
| 2 | -46.69 | 0.58 | air |  |
| 3 | 449.55 | 3.59 | 1.49023 / 57.6 | element 2 |
| 4 | -7.717 | d4 | air |  |
| 5 | -12.836 | 2.13 | 1.49023 / 57.6 | element 3 |
| 6 | 2554.35 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 11.35691 | -1.0364E-04 | 4.7437E-10 | -3.8889E-15 | -5.4394E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.742 | mm | 0.127 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 39.985 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 57.367 | mm | 0.229 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.327 | mm | 0.0533 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.92 | mm | 0.0957 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.26 | mm | 0.185 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | -26.18 | mm | 0.209 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -42.63 | mm | 0.341 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | 15.52 | mm | 0.124 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
