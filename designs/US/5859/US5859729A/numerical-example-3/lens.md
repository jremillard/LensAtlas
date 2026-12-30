# Zoom lens, 8 elements, 28.9 to 77.18 mm, f/4.42 to 5.88

- lens: US5859729A/numerical-example-3
- source: US5859729A
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 77.18
- f_number: 4.42 to 5.88
- half_field_deg: 36.8 to 15.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a 35 mm single-lens reflex or compact camera, 28.9 to 77.18 mm. Four
groups: positive, negative, positive, positive. It needs only 8 lenses and one surface is aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 4.42 | 36.8 | 2.34 | 15.15 | 5.18 | 40.10046 |
| 2 | 47.2 | not given | not given | 11.19 | 7.47 | 4.09 | 49.62632 |
| 3 | 77.18 | 5.88 | 15.65 | 21.57 | 1.5 | 3.43 | 57.12268 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.31 | 1.5 | 1.84665 / 23.8 | element 1 |
| 2 | 27.07 | 0.16 | air |  |
| 3 | 27.55 | 6.3 | 1.71299 / 53.8 | element 2 |
| 4 | 136.34 | d4 | air |  |
| 5 | 99.37 | 1.1 | 1.71299 / 53.8 | element 3 |
| 6 | 11.26 | 5.52 | air |  |
| 7 | -112.32 | 1 | 1.71299 / 53.8 | element 4 |
| 8 | 24.51 | 0.12 | air |  |
| 9 | 17.19 | 3.1 | 1.76182 / 26.5 | element 5 |
| 10 | 81.14 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 18.98 | 3.25 | 1.71999 / 50.3 | element 6 |
| 13 | -17.39 | 0.08 | air |  |
| 14 | -16.95 | 1 | 1.78472 / 25.7 | element 7 |
| 15 | -385.26 | 4.36 | air |  |
| 16 | infinity | d16 | air | flare cutter |
| 17 | -63.59 | 2 | 1.49171 / 57.4 | element 8 |
| 18 | -32.42 | d18 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 6.434E-05 | 3.126E-07 | -2.118E-09 | 5.641E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 47.2 | mm | 0.189 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 77.18 | mm | 0.309 | printed | Numerical Example 3 in text.md |
| f1 | focal length of group 1 | d line | 75.43 | mm | 0.91 | printed | Table 8 (ratio to the shortest focal length) |
| f2 | focal length of group 2 | d line | -17.66 | mm | 0.21 | printed | Table 8 (ratio to the shortest focal length) |
| f3 | focal length of group 3 | d line | 28.15 | mm | 0.34 | printed | Table 8 (ratio to the shortest focal length) |
| f4 | focal length of group 4 | d line | 131.78 | mm | 1.58 | printed | Table 8 (ratio to the shortest focal length) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space of the table of the patent (0.00 at the wide end) tells how far the fourth group
  has moved; the patent does not print the distance to the film. The paraxial image is used. It
  agrees with the movement to 0.05 mm at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
