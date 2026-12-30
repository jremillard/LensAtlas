# Zoom lens with a gradient-index lens, 7 elements, 1 to 5.7, f/1.85 to 2.6

- lens: US5321552A/embodiment-1
- source: US5321552A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 1.85 to 2.6
- half_field_deg: 28 to 5.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha for video cameras from the patent "Rear-focus-type zoom lens
equipped with index-distribution-type lens". It has 7 elements. The index of one of them changes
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 28 | 0.17 | 1.89 | 0.83 | 0.62874 |
| 2 | 2.65 | not given | not given | 1.21 | 0.84 | 0.43 | 1.0418 |
| 3 | 5.7 | 2.6 | 5.3 | 1.82 | 0.23 | 0.83 | 0.63435 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.608 | 0.715 | gradient 1 |  |
| 2 | -39.624 | d2 | air |  |
| 3 | 6.473 | 0.083 | 1.883 / 40.8 |  |
| 4 | 0.765 | 0.391 | air |  |
| 5 | -1.346 | 0.083 | 1.51742 / 52.4 |  |
| 6 | 1.126 | 0.282 | 1.84666 / 23.8 |  |
| 7 | 18.137 | d7 | air |  |
| 8 | infinity | 0.2 | air | stop |
| 9 | 1.917 | 0.482 | 1.58913 / 61.2 | asphere |
| 10 | -9.928 | d10 | air |  |
| 11 | 2.755 | 0.083 | 1.84666 / 23.8 |  |
| 12 | 1.208 | 0.032 | air |  |
| 13 | 1.375 | 0.624 | 1.58913 / 61.2 |  |
| 14 | -2.045 | 0.831 | air | asphere |
| 15 | infinity | 1.081 | 1.51633 / 64.1 | filter |
| 16 | infinity | d16 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -4.248E-02 | -6.468E-03 | -5.306E-03 |
| 14 | 0 | 1.14E-02 | -6.871E-03 | -5.809E-02 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -1.6514E-02 | -8.0484E-04 | 5.6222E-04 |
| 1 | 0.4358 | 1.662 | -1.3584E-02 | -1.1596E-04 | 1.576E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 2.65 | mm | 0.0159 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.0342 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a shortest focal length of 1.
- The patent gives the gradient for the d line and the g line.
- The power of ten of B of the last aspheric surface is printed as "x ^-2". Used here: 10^-2.
- The table was read by an AI from the text of the patent and traced before it was taken.
