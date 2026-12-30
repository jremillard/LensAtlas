# Zoom lens, 7 elements, 39.164 to 101.013 mm, f/4.6 to 9.2

- lens: US5576891A/embodiment-14
- source: US5576891A
- example: Embodiment 14 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.164 to 101.013
- f_number: 4.6 to 9.2
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
1 aspheric surface. The focal length is 39.164 to 101.013 mm at f/4.6 to 9.2, with a half field of
28.3 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.164 | 4.6 | 28.3 | 16.4 | 7.414715 |
| 2 | 63.198 | not given | not given | 7.82 | 31.98879 |
| 3 | 101.013 | 9.2 | 12 | 2.5 | 71.67763 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.779 | 2.11 | 1.56732 / 42.84 | element 1 |
| 2 | 35.307 | 1.94 | air |  |
| 3 | -16.278 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 15.508 | 5 | 1.58913 / 61.25 | element 3 |
| 5 | -18.152 | 0.35 | air |  |
| 6 | 54.081 | 3.42 | 1.58313 / 59.46 | element 4, asphere |
| 7 | -20.291 | 0.5 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -57.194 | 2.96 | 1.70154 / 41.15 | element 5 |
| 10 | -19.941 | 2.28 | air |  |
| 11 | -18.437 | 1.5 | 1.7433 / 49.22 | element 6 |
| 12 | -481.7 | 3.65 | air |  |
| 13 | -16.573 | 1.8 | 1.5168 / 64.2 | element 7 |
| 14 | -44.162 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 19.38562 | -1.96417E-05 | 1.65643E-07 | -5.12288E-09 | 4.99354E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.164 | mm | 0.157 | printed | Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 63.198 | mm | 0.253 | printed | Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 101.013 | mm | 1.2 | printed | Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `f_3` is printed as 101.013 and follows as 102.013; doubtful.
- The table was read by an AI from the text of the patent and traced before it was taken.
