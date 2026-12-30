# Zoom lens, 5 elements, 4.50 to 10.00 mm, f/3.5 to 5.1

- lens: US7177096B2/embodiment-1
- source: US7177096B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.50 to 10.00
- f_number: 3.5 to 5.1
- half_field_deg: 36 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.50 to 10.00 mm at f/3.5 to 5.1, with a half field of 36 to
16.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.50 | 3.5 | 36 | 6.49 | 4.3 | 1.03839 |
| 2 | 7.00 | 4.2 | 23 | 2.5 | 6.03 | 1.040421 |
| 3 | 10.00 | 5.1 | 16.2 | 0.34 | 8.11 | 1.045301 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125 | 0.6 | 1.78619 / 47.8 | element 1 |
| 2 | 3.446 | 0.98 | air |  |
| 3 | 6.162 | 1 | 1.60585 / 27 | element 2, asphere |
| 4 | 50.043 | d4 | air | asphere |
| 5 | infinity | 0.5 | air | stop |
| 6 | 3.42 | 1.46 | 1.77671 / 48.1 | element 3 |
| 7 | -5.541 | 1.19 | 1.834 / 32.4 | element 4 |
| 8 | 3.176 | 0.38 | air |  |
| 9 | 2.489 | 1.37 | 1.66626 / 55.2 | element 5, asphere |
| 10 | 6.55 | d10 | air | asphere |
| 11 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 0.00079607 | -0.00010315 | 7.3872e-06 |
| 4 | 0 | -0.00079657 | -0.00016435 |  |
| 9 | 0 | -3.4487e-05 | -0.00056528 |  |
| 10 | 0 | 0.01732 | 0.0026085 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50 | mm | 0.018 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 7.00 | mm | 0.028 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 10.00 | mm | 0.04 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.04 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.04 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.04 | mm | 0.00689 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The last element of the second group: the patent prints the index 1.6626 for an Abbe number of
  55.2. With 1.66626, the index printed for the same glass in embodiments 4 and 5, all printed focal
  lengths and back focal distances follow.
- The patent gives the stop only in words, 0.5 in front of its surface 5. It is surface 5 here, so
  the later surfaces have a number that is higher by one than in the patent.
