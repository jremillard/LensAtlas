# Zoom lens, 10 elements, 3.73 to 73.85 mm, f/1.85 to 3.64

- lens: US6972909B2/embodiment-1
- source: US6972909B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.73 to 73.85
- f_number: 1.85 to 3.64
- half_field_deg: 28.2 to 1.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 2 aspheric surfaces. The focal length is 3.73 to 73.85 mm at
f/1.85 to 3.64, with a half field of 28.2 to 1.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.73 | 1.85 | 28.2 | 0.6 | 20.3 | 8 | 4.9 | 1.882238 |
| 2 | 24 | not given | not given | 14.87 | 6.03 | 3.26 | 9.64 | 1.879283 |
| 3 | 73.85 | 3.64 | 1.55 | 18.9 | 2 | 10.49 | 2.41 | 1.885622 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.186 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 21.028 | 4.9 | 1.603112 / 60.6 | element 2 |
| 3 | -417.918 | 0.2 | air |  |
| 4 | 19.953 | 2.8 | 1.696797 / 55.5 | element 3 |
| 5 | 58.07 | d5 | air |  |
| 6 | 26.992 | 0.8 | 1.882997 / 40.8 | element 4 |
| 7 | 6.11 | 2.1 | air |  |
| 8 | -12.454 | 0.7 | 1.772499 / 49.6 | element 5 |
| 9 | 7.441 | 0.9 | air |  |
| 10 | 9.664 | 1.75 | 1.92286 / 18.9 | element 6 |
| 11 | 37.556 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 7.538 | 3.8 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -27.639 | 0.2 | air | asphere |
| 15 | 11.506 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 6.628 | d16 | air |  |
| 17 | 12.208 | 3.3 | 1.517417 / 52.4 | element 9 |
| 18 | -6.388 | 0.7 | 1.84666 / 23.9 | element 10 |
| 19 | -11.262 | d19 | air |  |
| 20 | infinity | 2.62 | 1.51633 / 64.1 | plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 | A11 |
|---|---|---|---|---|---|---|
| 13 | -0.836549 | 5.99648E-05 | -5.66319E-06 | 8.04577E-07 | -4.37113E-08 | 7.82311E-10 |
| 14 | -62.6116 | -1.10778E-04 | -5.06022E-05 | 5.45208E-06 | -2.67048E-07 | 4.93758E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.73 | mm | 0.0149 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 73.85 | mm | 0.295 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of embodiment 1 names its aspheric terms A', B', C', D', E'. They are the powers 3, 5,
  7, 9 and 11: with these real rays on the axis cross within 0.06 mm at all three positions, with
  other powers the blur is many times larger.
- The table was read by an AI from the text of the patent and traced before it was taken.
