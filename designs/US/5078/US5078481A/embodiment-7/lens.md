# Zoom lens, 12 elements, 36.2 to 194.06 mm, f/4.1 to 9.1

- lens: US5078481A/embodiment-7
- source: US5078481A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 194.06
- f_number: 4.1 to 9.1
- half_field_deg: 31 to 6.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Magnification changing lens". It has 12
elements and 1 aspheric surface. The focal length is 36.2 to 194.06 mm at f/4.1 to 9.1, with a half
field of 31 to 6.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.1 | 31 | 54.27 | 15.15 | 0.41 | 8.262838 |
| 2 | 95.65 | not given | not given | 12.05 | 14.02 | 15.93 | 23.95371 |
| 3 | 194.06 | 9.1 | 6.35 | 0.76 | 11.23 | 14.14 | 73.84415 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -171.46 | 1.44 | 1.6968 / 55.5 | element 1 |
| 2 | 45.33 | 0.19 | air |  |
| 3 | 33.77 | 5.81 | 1.72825 / 28.5 | element 2 |
| 4 | 45.85 | d4 | air |  |
| 5 | 40.07 | 3.37 | 1.53172 / 48.9 | element 3 |
| 6 | -283.17 | 0.18 | air |  |
| 7 | 25.52 | 4.46 | 1.56013 / 47 | element 4 |
| 8 | 314.9 | 1.84 | air |  |
| 9 | -75.66 | 7.06 | 1.84666 / 23.9 | element 5 |
| 10 | 57.02 | 2.58 | air |  |
| 11 | 146.48 | 4.21 | 1.70154 / 41.2 | element 6 |
| 12 | -76.87 | 1.2 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 64.38 | 4.15 | 1.60729 / 49.2 | element 7 |
| 15 | -22.04 | 0.54 | air |  |
| 16 | -23.2 | 1.21 | 1.757 / 47.8 | element 8 |
| 17 | -45.51 | 2.1 | air |  |
| 18 | -15.1 | 1.52 | 1.7725 / 49.6 | element 9, asphere |
| 19 | -46.74 | d19 | air |  |
| 20 | 3161.51 | 4.44 | 1.66998 / 39.3 | element 10 |
| 21 | -22.14 | 0.16 | air |  |
| 22 | -89.84 | 1.3 | 1.834 / 37.2 | element 11 |
| 23 | 531.68 | 6.04 | air |  |
| 24 | -15.39 | 1.52 | 1.62299 / 58.1 | element 12 |
| 25 | -45.66 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 18 | 0 | 2.19E-05 | 1.46E-07 | -4.18E-09 | 4.65E-11 | -1.04E-13 | 1.7E-15 | -2.58E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 95.65 | mm | 0.383 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 194.06 | mm | 0.776 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 194.85). All
  lengths are printed with two decimals, and at the long end the lens magnifies such rounding.
- The aspheric terms of surface 18 are printed as B to h; they belong to the powers 4 to 16 (A,
  zero, to the power 2).
- The radius of surface 5 is printed as 42.07, which gives focal lengths of 39.1, 110 and 252. With
  40.07, one digit changed, they agree with the printed ones, and so does the ratio of back focus to
  focal length, 0.23, in Table 2 of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
