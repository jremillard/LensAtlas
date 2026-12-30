# Compact camera zoom, 40 to 60 mm, F/4.5, example 3

- lens: US4726668A/example-3
- source: US4726668A
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40 to 60
- f_number: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very short zoom lens for compact 35 mm cameras, by Canon. Front and rear part move together, the
middle part with the diaphragm stands still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The asphere of this patent has terms with even and odd powers of r (A2 to A10). A2 changes the
  focal length.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d3 | d9 | focal length | F-number | half field (deg) | d11 |
|---|---|---|---|---|---|---|
| 1 | 0.96 | 25.7 | 40 | 4.5 | 28.4 | 5.028263 |
| 2 | 10.7 | 11.6 | 60 | 4.5 | 19.85 | 19.179841 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.82 | 7.18 | 1.755 / 52.3 | element 1 |
| 2 | -80.82 | 1.16 | 1.84666 / 23.9 | element 2 |
| 3 | 235.19 | d3 | air |  |
| 4 | -75.34 | 2.02 | 1.7552 / 27.5 | element 3 |
| 5 | 1366.95 | 1.36 | air |  |
| 6 | -17.11 | 6.39 | 1.7725 / 49.6 | element 4 |
| 7 | -20.91 | 0.76 | air |  |
| 8 | 102.44 | 1.21 | 1.6935 / 53.2 | element 5 |
| 9 | -45.27 | d9 | air | stop |
| 10 | -16.699 | 1.18 | 1.7725 / 49.6 | element 6, asphere |
| 11 | -34.715 | d11 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 0 | -2.302E-03 | 3.496E-05 | -1.81E-05 | -2.836E-06 | 1.198E-07 | 2.487E-08 | -4.546E-11 | -6.322E-11 | 4.069E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | table |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm just behind the second lens unit, without a distance. The last
  surface of that unit is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
