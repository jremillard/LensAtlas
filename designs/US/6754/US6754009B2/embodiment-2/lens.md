# Zoom lens, 11 elements, 2.58 to 24.85 mm, f/1.85 to 2.38

- lens: US6754009B2/embodiment-2
- source: US6754009B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.58 to 24.85
- f_number: 1.85 to 2.38
- half_field_deg: 25.15 to 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image taking apparatus having
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 2.58 to 24.85 mm at
f/1.85 to 2.38, with a half field of 25.15 to 2.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.58 | 1.85 | 25.15 | 0.48 | 10.59 | 3.48 | 2 | 0.429568 |
| 2 | 7.99 | not given | not given | 6.17 | 4.9 | 1.86 | 3.62 | 0.430983 |
| 3 | 24.85 | 2.38 | 2.8 | 9.59 | 1.48 | 2.78 | 2.7 | 0.4326098 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.508 | 0.95 | 1.84666 / 23.9 | element 1 |
| 2 | 14.082 | 4.96 | 1.696797 / 55.5 | element 2 |
| 3 | -130.554 | 0.15 | air |  |
| 4 | 11.869 | 2.35 | 1.696797 / 55.5 | element 3 |
| 5 | 30.458 | d5 | air |  |
| 6 | 29.599 | 0.5 | 1.882997 / 40.8 | element 4 |
| 7 | 3.514 | 1.65 | air |  |
| 8 | -4.666 | 0.5 | 1.743997 / 44.8 | element 5, asphere |
| 9 | 4.208 | 2.04 | 1.84666 / 23.9 | element 6 |
| 10 | -21.18 | d10 | air |  |
| 11 | infinity | 0.9 | air | stop |
| 12 | 3.835 | 2.4 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -205.544 | 0.13 | air | asphere |
| 14 | 5.533 | 0.55 | 1.84666 / 23.9 | element 8 |
| 15 | 3.395 | d15 | air |  |
| 16 | 5.623 | 2.35 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -4.457 | 0.5 | 1.84666 / 23.9 | element 10 |
| 18 | -11.017 | d18 | air |  |
| 19 | infinity | 2.81 | 1.51633 / 64.1 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -4.93661 | -5.26492E-03 | 9.96493E-05 | 3.82E-05 | -1.02467E-05 | 3.52663E-07 |
| 12 | -2.61918 | 4.88872E-03 | -1.53963E-04 | 1.2613E-05 | 1.15105E-06 | -1.09076E-08 |
| 13 | 906.059 | 1.69227E-03 | 1.92867E-05 | 2.23869E-05 | -2.39673E-07 | 2.54864E-07 |
| 16 | -13.3896 | 7.63907E-03 | -2.82305E-04 | -2.80274E-04 | 7.62791E-05 | -6.14683E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.58 | mm | 0.0103 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 7.99 | mm | 0.032 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 24.85 | mm | 0.0994 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- k of surface 16 is printed as +13.3896 and was read as negative: only then do the rays of the full
  aperture and of the field meet, at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
