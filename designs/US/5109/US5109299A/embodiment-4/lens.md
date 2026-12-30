# Zoom lens, 7 elements, 39.37 to 73.352 mm, f/4 to 7.453

- lens: US5109299A/embodiment-4
- source: US5109299A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.37 to 73.352
- f_number: 4 to 7.453
- half_field_deg: 28.788 to 16.432
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for compact cameras, a positive front group and a negative rear group. Two
lenses are plastic, one of them with an aspheric surface. It has seven elements. The focal length is
39.37 to 73.35 mm at f/4 to f/7.45.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.37 | 4 | 28.788 | 11.149 | 8.015 |
| 2 | 54.015 | not given | not given | 4.791 | 22.716 |
| 3 | 73.352 | 7.453 | 16.432 | 0.284 | 42.13 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.8903 | 2.9999 | 1.61272 / 58.75 | element 1 |
| 2 | 137.7096 | 1.3977 | air |  |
| 3 | -19.7917 | 2.1268 | 1.834 / 37.16 | element 2 |
| 4 | 42.6413 | 2.3807 | air |  |
| 5 | -398.6859 | 2.9998 | 1.49831 / 65.03 | element 3 |
| 6 | -14.8689 | 0.1498 | air |  |
| 7 | 35.7759 | 2.6999 | 1.54072 / 47.2 | element 4 |
| 8 | -47.1805 | 3.64 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -112.5633 | 2.9997 | 1.5005 / 56.68 | element 5 |
| 11 | -21.7957 | 0.1995 | air | asphere |
| 12 | -40.7167 | 1.3497 | 1.5005 / 56.68 | element 6 |
| 13 | 108.9122 | 5.3868 | air |  |
| 14 | -13.8486 | 1.5999 | 1.691 / 54.84 | element 7 |
| 15 | -48.4057 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -7.6641E-06 | 1.8777E-07 | -1.8097E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.37 | mm | 0.157 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.015 | mm | 0.12 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 54.015 | mm | 0.216 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.716 | mm | 0.12 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 73.352 | mm | 0.293 | printed | Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 42.13 | mm | 0.12 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric terms B, C, D are those of the powers 4, 6, 8; K = 1 in the patent means a sphere here (K
  = 0).
- The patent prints 2w = 147.136 to 122.424 degrees. These are 180 degrees minus the field, in
  reversed order: 57.58 degrees at the short and 32.86 degrees at the long end, which fits 35 mm
  film.
- The patent prints d8 = 1.6400. With 3.6400, one digit different, all three printed focal lengths
  and image distances follow to 5 digits; with 1.6400 the focal lengths are 9 to 19 percent off. The
  space D behind the stop would have to be wrong three times to explain it otherwise.
- The table was read by an AI from the text of the patent and traced before it was taken.
