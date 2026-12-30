# Video lens, 8 elements, 8.5 to 19 mm, f/2 to 2.7

- lens: US5054897A/embodiment-3
- source: US5054897A
- example: Embodiment 3 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.5 to 19
- f_number: 2 to 2.7
- half_field_deg: 27 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Ricoh Company, Ltd. from the patent "Plastic zoom lens". It has 8 elements and 4
aspheric surfaces. The focal length is 8.5 to 19 mm at f/2 to 2.7, with a half field of 27 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 8.5 | 2 | 27 | 20.565 | 7.919 | 0.9964767 |
| 2 | 12.7 | not given | not given | 9.31 | 11.51 | 0.9973723 |
| 3 | 19 | 2.7 | 12 | 1.783 | 16.878 | 0.9989616 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.804 | 1.2 | 1.834 / 37.3 | element 1 |
| 2 | 7.516 | 2.36 | air |  |
| 3 | -28.101 | 1.7 | 1.49154 / 57.8 | element 2, asphere |
| 4 | 14.729 | 0.88 | air |  |
| 5 | 14.479 | 2.5 | 1.585 / 29.3 | element 3 |
| 6 | -117.124 | d6 | air | asphere |
| 7 | infinity | 1.5 | air | stop |
| 8 | 46.328 | 2.1 | 1.62041 / 60.3 | element 4 |
| 9 | -30.848 | 0.2 | air |  |
| 10 | 8.912 | 5.1 | 1.49154 / 57.8 | element 5 |
| 11 | -25.95 | 0.45 | air | asphere |
| 12 | -17.645 | 3.14 | 1.585 / 29.3 | element 6, asphere |
| 13 | 6.927 | 1.67 | air |  |
| 14 | 13.147 | 2.7 | 1.51823 / 59 | element 7 |
| 15 | -18.399 | d15 | air |  |
| 16 | infinity | 5 | 1.5168 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -8.2036 | 7.1475E-06 | 3.0085E-09 |
| 6 | 290.833 | 1.507E-06 | -2.888E-07 |
| 11 | 0.19656 | 6.9726E-06 | -1.0028E-07 |
| 12 | 0.25215 | -8.6296E-07 | 1.1354E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.034 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 12.7 | mm | 0.0508 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is used as printed, in a formula with 1+K; B and C are the terms of 4th and 6th order.
- The table prints also small moves of the focus by temperature or pressure (delta bf); they are not
  used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
