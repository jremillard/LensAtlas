# Zoom lens with a gradient-index lens, 9 elements, 1 to 5.7, f/1.85 to 2.61

- lens: US5321552A/embodiment-3
- source: US5321552A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 1.85 to 2.61
- half_field_deg: 28.05 to 5.35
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
| 1 | 1 | 1.85 | 28.05 | 0.13 | 1.89 | 0.85 | 0.5076 |
| 2 | 2.63 | not given | not given | 1.18 | 0.84 | 0.37 | 0.99545 |
| 3 | 5.7 | 2.61 | 5.35 | 1.79 | 0.23 | 0.85 | 0.51171 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.413 | 0.141 | 1.80518 / 25.4 |  |
| 2 | 2.71 | 0.582 | 1.60311 / 60.7 |  |
| 3 | -15.678 | 0.033 | air |  |
| 4 | 2.416 | 0.357 | 1.804 / 46.6 |  |
| 5 | 8.039 | d5 | air |  |
| 6 | 9.604 | 0.083 | 1.883 / 40.8 |  |
| 7 | 0.799 | 0.379 | air |  |
| 8 | -1.222 | 0.083 | 1.51742 / 52.4 |  |
| 9 | 1.222 | 0.282 | 1.84666 / 23.8 |  |
| 10 | -232.481 | d10 | air |  |
| 11 | infinity | 0.199 | air | stop |
| 12 | 1.95 | 0.416 | gradient 1 |  |
| 13 | -23.935 | d13 | air |  |
| 14 | 2.806 | 0.083 | 1.84666 / 23.8 |  |
| 15 | 1.1 | 0.031 | air |  |
| 16 | 1.255 | 0.624 | 1.58313 / 59.4 |  |
| 17 | -2.191 | 0.831 | air | asphere |
| 18 | infinity | 1.081 | 1.51633 / 64.2 | filter |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -5.442E-03 | 7.177E-03 | -1.112E-01 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6229 | -9.5734E-02 | -1.036E-02 | 1.1001E-02 |
| 1 | 0.4358 | 1.6363 | -9.7169E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 2.63 | mm | 0.01578 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.0342 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a shortest focal length of 1.
- The patent gives the gradient for the d line and the g line.
- N1 of the gradient at the d line is printed as +9.5734 x 10^-2. Used here: -9.5734 x 10^-2. The
  value of the g line is negative (-9.7169 x 10^-2), and only with minus the three printed focal
  lengths follow (with plus: 1.34, 3.96 and 7.71).
- The table was read by an AI from the text of the patent and traced before it was taken.
