# Zoom lens, 4 elements, 7 to 14 mm, f/2.2 to 3.11

- lens: US4999007A/embodiment-6
- source: US4999007A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 14
- f_number: 2.2 to 3.11
- half_field_deg: 30.65 to 16.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 4 elements
and 3 aspheric surfaces. The focal length is 7 to 14 mm at f/2.2 to 3.11, with a half field of 30.65
to 16.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d3 | d5 | d8 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.2 | 30.65 | 23.773 | 0.8 | 0.8 | 14.72243 |
| 2 | 10 | not given | not given | 16.768 | 0.8 | 6.698 | 14.72247 |
| 3 | 14 | 3.11 | 16.05 | 12.098 | 0.8 | 14.562 | 14.72251 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.6096 | 1.2 | 1.49216 / 57.5 | element 1, asphere |
| 2 | 5.75 | d2 | air |  |
| 3 | infinity | d3 | air | stop |
| 4 | 22.0057 | 2.8 | 1.49216 / 57.5 | element 2 |
| 5 | -14.1089 | d5 | air | asphere |
| 6 | 39.1457 | 4.8 | 1.51633 / 64.15 | element 3 |
| 7 | -6.35 | 1.2 | 1.78472 / 25.68 | element 4 |
| 8 | -14.0783 | d8 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.4121E-04 | 1.0111E-06 | 1.346E-08 |
| 5 | 0 | 3.6912E-05 | 1.5117E-07 | -1.7931E-08 |
| 8 | 0 | -8.5254E-05 | 6.9883E-06 | -2.472E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.028 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.04 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 14 | mm | 0.056 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and field of the middle position are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
