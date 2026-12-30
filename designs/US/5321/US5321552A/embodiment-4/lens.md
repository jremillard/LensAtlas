# Zoom lens with a gradient-index lens, 8 elements, 1 to 5.7, f/1.85 to 2.65

- lens: US5321552A/embodiment-4
- source: US5321552A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 1.85 to 2.65
- half_field_deg: 28.05 to 5.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha for video cameras from the patent "Rear-focus-type zoom lens
equipped with index-distribution-type lens". It has 8 elements. The index of one of them changes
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 28.05 | 0.11 | 1.89 | 0.84 | 0.89789 |
| 2 | 2.68 | not given | not given | 1.15 | 0.84 | 0.39 | 1.3532 |
| 3 | 5.7 | 2.65 | 5.35 | 1.76 | 0.23 | 0.84 | 0.90679 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.755 | 0.141 | 1.80518 / 25.4 |  |
| 2 | 2.204 | 0.582 | 1.60311 / 60.7 |  |
| 3 | 73.27 | 0.033 | air |  |
| 4 | 2.376 | 0.357 | 1.804 / 46.6 |  |
| 5 | 9.817 | d5 | air |  |
| 6 | 5.639 | 0.083 | 1.883 / 40.8 |  |
| 7 | 0.74 | 0.394 | air |  |
| 8 | -1.168 | 0.083 | 1.51742 / 52.4 |  |
| 9 | 1.169 | 0.282 | 1.84666 / 23.8 |  |
| 10 | -37.983 | d10 | air |  |
| 11 | infinity | 0.199 | air | stop |
| 12 | 1.962 | 0.482 | 1.58313 / 59.4 | asphere |
| 13 | -7.85 | d13 | air |  |
| 14 | -3.626 | 0.332 | gradient 1 |  |
| 15 | -1.723 | 0.831 | air |  |
| 16 | infinity | 1.081 | 1.51633 / 64.2 | filter |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -5.064E-02 | 5.536E-03 | -8.944E-03 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -1.3212E-01 | 2.5799E-02 | 1.9533E-02 |
| 1 | 0.4358 | 1.68 | -1.0436E-01 | 6.0297E-02 | 2.0245E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 2.68 | mm | 0.01608 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.0342 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a shortest focal length of 1.
- The patent gives the gradient for the d line and the g line.
- The Abbe number of the fourth lens is printed as 10.8. Used here: 40.8, as for the same index in
  the other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
