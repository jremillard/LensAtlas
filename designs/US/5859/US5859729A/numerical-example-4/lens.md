# Zoom lens, 8 elements, 28.9 to 77.19 mm, f/4.6 to 5.88

- lens: US5859729A/numerical-example-4
- source: US5859729A
- example: Numerical Example 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 77.19
- f_number: 4.6 to 5.88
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
| 1 | 28.9 | 4.6 | 36.8 | 2.54 | 16.44 | 6.72 | 39.38487 |
| 2 | 47.98 | not given | not given | 12.17 | 7.64 | 5.37 | 49.73435 |
| 3 | 77.19 | 5.88 | 15.65 | 23.46 | 1.5 | 4.55 | 56.93436 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.76 | 1.5 | 1.84665 / 23.8 | element 1 |
| 2 | 29.12 | 0.22 | air |  |
| 3 | 29.85 | 6.2 | 1.69679 / 55.5 | element 2 |
| 4 | 140.64 | d4 | air |  |
| 5 | 103.86 | 1.1 | 1.69679 / 55.5 | element 3 |
| 6 | 11.59 | 5.71 | air |  |
| 7 | -288.85 | 1 | 1.77249 / 49.6 | element 4 |
| 8 | 24.66 | 0.12 | air |  |
| 9 | 17.41 | 3 | 1.80518 / 25.4 | element 5 |
| 10 | 67.94 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 18.2 | 1 | 1.84665 / 23.8 | element 6 |
| 13 | 10.59 | 0.15 | air |  |
| 14 | 10.82 | 3.2 | 1.69679 / 55.5 | element 7 |
| 15 | -198.16 | 4.93 | air |  |
| 16 | infinity | d16 | air | flare cutter |
| 17 | -26.41 | 2 | 1.49171 / 57.4 | element 8 |
| 18 | -19.8 | d18 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 4.908E-05 | 2.401E-07 | 1.049E-09 | 2.31E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Numerical Example 4 in text.md |
| f_2 | focal length | position 2 | 47.98 | mm | 0.192 | printed | Numerical Example 4 in text.md |
| f_3 | focal length | position 3 | 77.19 | mm | 0.309 | printed | Numerical Example 4 in text.md |
| f1 | focal length of group 1 | d line | 81.61 | mm | 0.98 | printed | Table 8 (ratio to the shortest focal length) |
| f2 | focal length of group 2 | d line | -18.93 | mm | 0.23 | printed | Table 8 (ratio to the shortest focal length) |
| f3 | focal length of group 3 | d line | 28.67 | mm | 0.34 | printed | Table 8 (ratio to the shortest focal length) |
| f4 | focal length of group 4 | d line | 146.52 | mm | 1.76 | printed | Table 8 (ratio to the shortest focal length) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space of the table of the patent (0.00 at the wide end) tells how far the fourth group
  has moved; the patent does not print the distance to the film. The paraxial image is used. It
  agrees with the movement to 0.05 mm at all positions.
- The patent prints D8 = 0.2, with one digit less than all others. With 0.12, the number in the
  other examples, the focal lengths and the movement of the film agree to 0.1 %. Read as 0.12.
- The table was read by an AI from the text of the patent and traced before it was taken.
