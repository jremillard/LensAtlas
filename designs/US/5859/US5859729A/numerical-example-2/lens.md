# Zoom lens, 8 elements, 28.9 to 77.19 mm, f/4.57 to 5.88

- lens: US5859729A/numerical-example-2
- source: US5859729A
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 77.19
- f_number: 4.57 to 5.88
- half_field_deg: 36.8 to 15.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a 35 mm single-lens reflex or compact camera, 28.9 to 77.19 mm. Four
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
| 1 | 28.9 | 4.57 | 36.8 | 2.23 | 16.41 | 5.09 | 39.43904 |
| 2 | 47.93 | not given | not given | 10.82 | 7.74 | 3.96 | 49.24349 |
| 3 | 77.19 | 5.88 | 15.65 | 20.92 | 1.5 | 3.15 | 56.29744 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.17 | 1.5 | 1.84665 / 23.8 | element 1 |
| 2 | 26.55 | 0.18 | air |  |
| 3 | 27.01 | 6.7 | 1.71299 / 53.8 | element 2 |
| 4 | 134.87 | d4 | air |  |
| 5 | 108.06 | 1.1 | 1.71299 / 53.8 | element 3 |
| 6 | 11.22 | 4.73 | air |  |
| 7 | -133.04 | 1 | 1.71299 / 53.8 | element 4 |
| 8 | 25.37 | 0.12 | air |  |
| 9 | 16.87 | 3 | 1.76182 / 26.5 | element 5 |
| 10 | 78.12 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 18.89 | 3.15 | 1.71999 / 50.3 | element 6 |
| 13 | -18.17 | 0.15 | air |  |
| 14 | -17.41 | 1 | 1.78472 / 25.7 | element 7 |
| 15 | -949.72 | 4.88 | air |  |
| 16 | infinity | d16 | air | flare cutter |
| 17 | -49.86 | 1.5 | 1.49171 / 57.4 | element 8 |
| 18 | -27.09 | d18 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 6.365E-05 | 1.177E-07 | 5.752E-09 | -2.328E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 47.93 | mm | 0.192 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 77.19 | mm | 0.309 | printed | Numerical Example 2 in text.md |
| f1 | focal length of group 1 | d line | 75.54 | mm | 0.91 | printed | Table 8 (ratio to the shortest focal length) |
| f2 | focal length of group 2 | d line | -18.47 | mm | 0.22 | printed | Table 8 (ratio to the shortest focal length) |
| f3 | focal length of group 3 | d line | 29.19 | mm | 0.35 | printed | Table 8 (ratio to the shortest focal length) |
| f4 | focal length of group 4 | d line | 118.2 | mm | 1.42 | printed | Table 8 (ratio to the shortest focal length) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space of the table of the patent (0.00 at the wide end) tells how far the fourth group
  has moved; the patent does not print the distance to the film. The paraxial image is used. It
  agrees with the movement to 0.05 mm at all positions.
- The patent prints R18 = -29.09. With it the focal lengths are 5 to 8 % too long and the film does
  not stay in place; with -27.09 both agree at all three positions to 0.1 %. Read as -27.09.
- The table was read by an AI from the text of the patent and traced before it was taken.
