# Zoom lens, 8 elements, 28.82 to 82.8 mm, f/4.5 to 5.8

- lens: US5434710A/embodiment-1
- source: US5434710A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.82 to 82.8
- f_number: 4.5 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system comprising three lens
units". It has 8 elements and one aspheric surface. The focal length is 28.82 to 82.8 mm at f/4.5 to
5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.82 | 4.5 | not given | 42.52 | 7.74 | 38.852478 |
| 2 | 48.8 | 5.1 | not given | 16.83 | 5.85 | 54.695412 |
| 3 | 82.8 | 5.8 | not given | 2 | 3.9 | 80.810985 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.667 | 2.07 | 1.72916 / 54.68 | element 1 |
| 2 | 27.088 | 8.05 | air |  |
| 3 | 148.822 | 1.55 | 1.734 / 51.49 | element 2 |
| 4 | 32.842 | 4.56 | air |  |
| 5 | 30.12 | 4.14 | 1.78472 / 25.71 | element 3 |
| 6 | 49.266 | d6 | air |  |
| 7 | 22.035 | 3.83 | 1.5725 / 57.76 | element 4 |
| 8 | -2974.406 | 0.1 | air |  |
| 9 | 35.604 | 2.21 | 1.63854 / 55.38 | element 5 |
| 10 | 97.166 | 1.24 | air |  |
| 11 | -61.647 | 1 | 1.78472 / 25.71 | element 6 |
| 12 | 60.047 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 32.774 | 4.77 | 1.65844 / 50.86 | element 7 |
| 15 | -42.286 | 2.87 | air |  |
| 16 | -98.504 | 2.48 | 1.757 / 47.87 | element 8, asphere |
| 17 | 38.557 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -3.7466E-05 | -8.2306E-08 | 5.0944E-10 | -5.1942E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.82 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.87 | mm | 0.155 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 48.8 | mm | 0.195 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.72 | mm | 0.219 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 82.8 | mm | 0.331 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 80.84 | mm | 0.323 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
