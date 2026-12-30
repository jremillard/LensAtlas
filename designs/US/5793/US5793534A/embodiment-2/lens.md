# Zoom lens, embodiment 2

- lens: US5793534A/embodiment-2
- source: US5793534A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.985 to 57.568
- f_number: 2.9 to 5.64
- half_field_deg: 37.31 to 20.69
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Fast wide angle zoom lens". It
has 11 elements and 2 aspheric surfaces. The focal length is 28.985 to 57.568 mm at f/2.9 to 5.64,
with a half field of 37.31 to 20.69 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 28.985 | 2.9 | 37.31 | 8.7178 | 8.6421 | 6.521 |
| 2 | 57.568 | 5.64 | 20.69 | 1.5 | 1.1785 | 35.865 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -472.291 | 1.76 | 1.702 / 40.2 | element 1 |
| 2 | 24.341 | 3.6 | air |  |
| 3 | 33.837 | 2.52 | 1.84666 / 23.78 | element 2 |
| 4 | 1469.995 | d4 | air |  |
| 5 | infinity | 2.67 | air | stop |
| 6 | 22.527 | 4.5 | 1.58913 / 61.25 | element 3 |
| 7 | -13.461 | 3.53 | 1.81474 / 37.03 | element 4 |
| 8 | 32.067 | 0.85 | air | asphere |
| 9 | -47.523 | 1.11 | 1.80518 / 25.46 | element 5 |
| 10 | -140.9 | 0.29 | air |  |
| 11 | -53.073 | 1.77 | 1.713 / 53.94 | element 6 |
| 12 | -19.074 | 0.1 | air |  |
| 13 | 106.317 | 3 | 1.84666 / 23.78 | element 7 |
| 14 | 38.45 | 5 | 1.744 / 44.9 | element 8 |
| 15 | -18.784 | d15 | air | asphere |
| 16 | -64.742 | 2.91 | 1.84666 / 23.78 | element 9 |
| 17 | -25.928 | 0.12 | air |  |
| 18 | -65.354 | 1.76 | 1.7995 / 42.34 | element 10 |
| 19 | 58.26 | 7.27 | air |  |
| 20 | -13.725 | 1.76 | 1.8042 / 46.5 | element 11 |
| 21 | -40.624 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -41.7255750051 | 2.149272994696E-04 | -2.477580347496E-06 | 3.917726083874E-08 | -2.825440769875E-10 |
| 15 | 0 | -8.013642300737E-06 | -9.849692443143E-08 | -4.016660534087E-10 | -1.653245428305E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 6.521 | mm | 0.006 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 35.865 | mm | 0.006 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the spaces the other way round: z1 from 8.7178 to 8.6421 and z2 from 1.5000 to
  1.1785. Read as z1 from 8.7178 to 1.5000 and z2 from 8.6421 to 1.1785 the image distances come out
  exactly as printed.
- The table prints the focal lengths 29.984 and 57.657. The lens gives 28.985 and 57.568; the image
  distances agree to 0.001 mm, so the printed focal lengths are taken as misprints and are not
  expected values.
- The table was read by an AI from the text of the patent and traced before it was taken.
