# Zoom lens, 7 elements, 36.2 to 67.59 mm, f/4.6 to 5.62

- lens: US5859729A/numerical-example-7
- source: US5859729A
- example: Numerical Example 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.59
- f_number: 4.6 to 5.62
- half_field_deg: 30.85 to 17.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a 35 mm single-lens reflex or compact camera, 36.2 to 67.59 mm. Four
groups: positive, negative, positive, positive. It needs only 7 lenses and two surfaces are
aspheric.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.6 | 30.85 | 5.5 | 15.51 | 5.41 | 39.63836 |
| 2 | 48.98 | not given | not given | 13.81 | 9.89 | 4.91 | 44.93041 |
| 3 | 67.59 | 5.62 | 17.75 | 22.25 | 4.62 | 4.61 | 50.85694 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.42 | 5.5 | 1.69679 / 55.5 | element 1 |
| 2 | 1137.89 | 0.1 | air |  |
| 3 | 497.78 | 1.5 | 1.84665 / 23.8 | element 2 |
| 4 | 101.62 | d4 | air |  |
| 5 | -198.04 | 1.1 | 1.69679 / 55.5 | element 3 |
| 6 | 11.81 | 3.45 | air |  |
| 7 | 19.09 | 3.1 | 1.58306 / 30.2 | element 4 |
| 8 | 45.3 | d8 | air | asphere |
| 9 | infinity | 0.5 | air | stop |
| 10 | 17.65 | 3.5 | 1.69679 / 55.5 | element 5 |
| 11 | -34.72 | 2.74 | air |  |
| 12 | -21.4 | 1 | 1.84665 / 23.8 | element 6 |
| 13 | -99.52 | 1.38 | air |  |
| 14 | infinity | d14 | air | flare cutter |
| 15 | -49.01 | 2 | 1.49171 / 57.4 | element 7 |
| 16 | -30.52 | d16 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -3.917E-05 | -3.86E-08 | -1.616E-09 |
| 16 | 0 | 7.447E-05 | 2.276E-07 | 2.956E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Numerical Example 7 in text.md |
| f_2 | focal length | position 2 | 48.98 | mm | 0.196 | printed | Numerical Example 7 in text.md |
| f_3 | focal length | position 3 | 67.59 | mm | 0.27 | printed | Numerical Example 7 in text.md |
| f1 | focal length of group 1 | d line | 103.17 | mm | 1.24 | printed | Table 8 (ratio to the shortest focal length) |
| f2 | focal length of group 2 | d line | -23.96 | mm | 0.29 | printed | Table 8 (ratio to the shortest focal length) |
| f3 | focal length of group 3 | d line | 29.25 | mm | 0.35 | printed | Table 8 (ratio to the shortest focal length) |
| f4 | focal length of group 4 | d line | 158.92 | mm | 1.91 | printed | Table 8 (ratio to the shortest focal length) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space of the table of the patent (0.00 at the wide end) tells how far the fourth group
  has moved; the patent does not print the distance to the film. The paraxial image is used. It
  agrees with the movement to 0.05 mm at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
