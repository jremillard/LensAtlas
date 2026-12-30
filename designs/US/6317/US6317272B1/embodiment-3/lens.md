# Zoom lens, 10 elements, 8.11 to 45 mm, f/2.88 to 3.08

- lens: US6317272B1/embodiment-3
- source: US6317272B1
- example: Embodiment 3, tables 5 and 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.11 to 45
- f_number: 2.88 to 3.08
- half_field_deg: 33 to 6.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements and 2
aspheric surfaces. The focal length is 8.11 to 45 mm at f/2.88 to 3.08, with a half field of 33 to
6.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.11 | 2.88 | 33 | 1 | 19 | 8.721 | 16.712 | -6.7524e-05 |
| 2 | 20.3 | not given | not given | 11.455 | 8.545 | 4.972 | 20.461 | 0.0004239832 |
| 3 | 45 | 3.08 | 6.1 | 18.313 | 1.687 | 4.837 | 20.596 | -8.51088e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.0657 | 1.49999 | 1.84666 / 23.8 | element 1 |
| 2 | 30.5464 | 6.74895 | 1.497 / 81.5 | element 2 |
| 3 | -211.7404 | 0.1 | air |  |
| 4 | 26.7405 | 4.37914 | 1.713 / 53.9 | element 3 |
| 5 | 95.7874 | d5 | air |  |
| 6 | -9103.4885 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 8.4282 | 3.44255 | air |  |
| 8 | -21.6421 | 1.46263 | 1.52249 / 59.8 | element 5 |
| 9 | 10.0336 | 3.10282 | 1.84666 / 23.8 | element 6 |
| 10 | 46.1903 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 16.4229 | 2.08166 | 1.5176 / 63.5 | element 7, asphere |
| 13 | -400.1927 | d13 | air |  |
| 14 | 13.1863 | 1.8 | 1.84666 / 23.8 | element 8 |
| 15 | 7.3701 | 3.20712 | 1.48749 / 70.4 | element 9 |
| 16 | -21.152 | 1.20435 | air |  |
| 17 | -6.5727 | 1.84345 | 1.5176 / 63.5 | element 10 |
| 18 | -6.4671 | d18 | air | asphere |
| 19 | infinity | 1.2 | 1.5168 / 64.2 | cover glass |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.0735358344 | -3.802321152E-05 | -5.752001227E-07 | 3.949579841E-08 | -1.128302302E-09 |
| 18 | -0.2657297249 | 4.041192633E-05 | -1.44702666E-06 | 1.485066987E-08 | -9.926608602E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.11 | mm | 0.0324 | printed | Embodiment 3, tables 5 and 6, in text.md |
| f_2 | focal length | position 2 | 20.3 | mm | 0.0812 | printed | Embodiment 3, tables 5 and 6, in text.md |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | Embodiment 3, tables 5 and 6, in text.md |
| total | distance from surface 1 to the paraxial image | position 1 | 80 | mm | 0.06 | printed | text below the table, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the aspheric terms calls them A_2 to A_5. The formula in the text shows that they
  belong to the powers 4, 6, 8 and 10.
- The table was read by an AI from the text of the patent and traced before it was taken.
