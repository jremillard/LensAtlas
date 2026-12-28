# Zoom lens, 9 elements, 3.315 to 9.504 mm, f/2.86 to 4.53

- lens: US7301576B2/embodiment-1
- source: US7301576B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.315 to 9.504
- f_number: 2.86 to 4.53
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic imaging apparatus". It has 9 elements
and 7 aspheric surfaces. The focal length is 3.315 to 9.504 mm at f/2.86 to 4.53. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.31484 | 2.8634 | not given | 0.71912 | 4.66118 | 3.98987 | 0.99172 | 0.86249 | 0.64778 |
| 2 | 5.61627 | 3.5902 | not given | 2.82135 | 2.5535 | 2.38785 | 2.60884 | 0.86226 | 0.63255 |
| 3 | 9.50358 | 4.5306 | not given | 4.73242 | 0.64782 | 0.7191 | 4.26108 | 0.86394 | 0.64769 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.8055 | 5.904 | 1.80518 / 25.42 | element 1, asphere |
| 2 | infinity | 0.108 | air |  |
| 3 | 6.9176 | 1.656 | 1.788 / 47.37 | element 2, asphere |
| 4 | -26.3233 | d4 | air |  |
| 5 | -8.8537 | 0.576 | 1.7432 / 49.34 | element 3, asphere |
| 6 | 3.647 | 0.432 | air | asphere |
| 7 | 5.2606 | 1.08 | 1.84666 / 23.78 | element 4 |
| 8 | 21.8136 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 7.4954 | 4.2382 | 1.6935 / 53.21 | element 5, asphere |
| 11 | -4.9961 | 0.108 | air | asphere |
| 12 | 6.0853 | 1.7991 | 1.51742 / 52.43 | element 6 |
| 13 | -7.7353 | 0.504 | 1.84666 / 23.78 | element 7 |
| 14 | 2.988 | d14 | air |  |
| 15 | 4.3888 | 1.296 | 1.48749 / 70.23 | element 8 |
| 16 | 6.9896 | d16 | air |  |
| 17 | 6.3039 | 1.296 | 1.58423 / 30.49 | element 9, asphere |
| 18 | infinity | 0.504 | air |  |
| 19 | infinity | 0.432 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.5676E-03 | -6.2005E-05 | 1.189E-06 |
| 3 | 0 | -1.3981E-03 | 7.4261E-06 | 1.3153E-07 |
| 5 | 0 | -2.2808E-03 | 6.674E-04 | -5.4806E-05 |
| 6 | 0 | -5.04E-03 | 9.2907E-04 | -1.1383E-04 |
| 10 | 0 | -2.4253E-03 | -7.7E-05 | -2.7271E-05 |
| 11 | 0 | 5.4258E-04 | -8.1053E-05 | -2.581E-06 |
| 17 | 0 | 3.5183E-04 | 1.1576E-04 | -2.5892E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.31484 | mm | 0.0133 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.64778 | mm | 0.006 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 5.61627 | mm | 0.0225 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.63255 | mm | 0.006 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 9.50358 | mm | 0.038 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.64769 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07301576-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
