# Zoom lens, 9 elements, 28.9 to 101.49 mm, f/4.06 to 5.76

- lens: US5859729A/numerical-example-5
- source: US5859729A
- example: Numerical Example 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 101.49
- f_number: 4.06 to 5.76
- half_field_deg: 36.8 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a 35 mm single-lens reflex or compact camera, 28.9 to 101.49 mm. Four
groups: positive, negative, positive, positive. It needs only 9 lenses and two surfaces are
aspheric.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 4.06 | 36.8 | 2.33 | 19.16 | 3.92 | 43.76502 |
| 2 | 54.08 | not given | not given | 14.3 | 8.93 | 2.34 | 57.58781 |
| 3 | 101.49 | 5.76 | 12.05 | 28.36 | 1.5 | 1.26 | 68.46852 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45 | 1.5 | 1.84665 / 23.8 | element 1 |
| 2 | 32.33 | 0.29 | air |  |
| 3 | 33.32 | 7.4 | 1.71299 / 53.8 | element 2 |
| 4 | 319.48 | d4 | air |  |
| 5 | 66.32 | 1.1 | 1.69679 / 55.5 | element 3, asphere |
| 6 | 12.77 | 5.92 | air |  |
| 7 | -46.98 | 1 | 1.69679 / 55.5 | element 4 |
| 8 | 28.07 | 0.12 | air |  |
| 9 | 21.09 | 2.7 | 1.84665 / 23.8 | element 5 |
| 10 | 85.54 | d10 | air |  |
| 11 | infinity | 0.4 | air | stop |
| 12 | 18.74 | 3.3 | 1.60311 / 60.7 | element 6 |
| 13 | -34.45 | 1.25 | air |  |
| 14 | -25.89 | 1 | 1.84665 / 23.8 | element 7 |
| 15 | -234.67 | 8.02 | air |  |
| 16 | infinity | d16 | air | flare cutter |
| 17 | 28.6 | 4.1 | 1.6779 / 55.3 | element 8 |
| 18 | -34.68 | 0.12 | air | asphere |
| 19 | -92.58 | 1.2 | 1.77249 / 49.6 | element 9 |
| 20 | 44.71 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.606E-06 | -1.962E-09 | -1.383E-11 | 2.549E-14 |
| 18 | 0 | 4.417E-05 | 1.414E-08 | 1.06E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Numerical Example 5 in text.md |
| f_2 | focal length | position 2 | 54.08 | mm | 0.216 | printed | Numerical Example 5 in text.md |
| f_3 | focal length | position 3 | 101.49 | mm | 0.406 | printed | Numerical Example 5 in text.md |
| f1 | focal length of group 1 | d line | 82.83 | mm | 0.99 | printed | Table 8 (ratio to the shortest focal length) |
| f2 | focal length of group 2 | d line | -18 | mm | 0.22 | printed | Table 8 (ratio to the shortest focal length) |
| f3 | focal length of group 3 | d line | 43.32 | mm | 0.52 | printed | Table 8 (ratio to the shortest focal length) |
| f4 | focal length of group 4 | d line | 54.04 | mm | 0.65 | printed | Table 8 (ratio to the shortest focal length) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space of the table of the patent (0.00 at the wide end) tells how far the fourth group
  has moved; the patent does not print the distance to the film. The paraxial image is used. It
  agrees with the movement to 0.05 mm at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
