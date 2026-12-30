# Zoom lens with a gradient-index lens, 9 elements, 1 to 5.69, f/1.85 to 2.65

- lens: US5321552A/embodiment-2
- source: US5321552A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.69
- f_number: 1.85 to 2.65
- half_field_deg: 26.9 to 5.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha for video cameras from the patent "Rear-focus-type zoom lens
equipped with index-distribution-type lens". It has 9 elements. The index of one of them changes
with the distance from the axis, which saves lenses. The lengths are for a shortest focal length of
1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 26.9 | 0.14 | 1.77 | 0.79 | 0.65194 |
| 2 | 2.67 | not given | not given | 1.12 | 0.79 | 0.32 | 1.1252 |
| 3 | 5.69 | 2.65 | 5.1 | 1.69 | 0.22 | 0.78 | 0.67572 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.104 | 0.134 | 1.80518 / 25.4 |  |
| 2 | 2.485 | 0.555 | 1.60311 / 60.7 |  |
| 3 | -15.459 | 0.031 | air |  |
| 4 | 2.345 | 0.341 | 1.804 / 46.6 |  |
| 5 | 8.535 | d5 | air |  |
| 6 | 4.43 | 0.079 | 1.883 / 40.8 |  |
| 7 | 0.799 | 0.381 | air |  |
| 8 | -1.034 | 0.079 | gradient 1 |  |
| 9 | 1.107 | 0.269 | 1.84666 / 23.8 |  |
| 10 | 10.856 | d10 | air |  |
| 11 | infinity | 0.19 | air | stop |
| 12 | 1.684 | 0.46 | 1.58313 / 59.4 | asphere |
| 13 | -8.244 | d13 | air |  |
| 14 | 2.788 | 0.079 | 1.84666 / 23.8 |  |
| 15 | 1.09 | 0.034 | air |  |
| 16 | 1.22 | 0.595 | 1.58313 / 59.4 |  |
| 17 | -2.003 | 0.793 | air | asphere |
| 18 | infinity | 1.031 | 1.51633 / 64.1 | filter |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -5.581E-02 | -3.566E-03 | -8.379E-03 |
| 17 | 0 | 1.48E-03 | 2.48E-02 | -1.284E-01 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.5174 | 3.3546E-02 | -8.1654E-02 | 3.3958E-01 |
| 1 | 0.4358 | 1.5297 | -5.3617E-03 | 1.2399E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 2.67 | mm | 0.01602 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 5.69 | mm | 0.03414 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a shortest focal length of 1.
- The patent gives the gradient for the d line and the g line.
- The power of ten of B of the last aspheric surface is printed as "x ^-3". Used here: 10^-3.
- The table was read by an AI from the text of the patent and traced before it was taken.
