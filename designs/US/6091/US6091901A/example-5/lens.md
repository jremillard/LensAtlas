# Zoom lens, 8 elements, 28.84 to 135.8 mm, f/4.6 to 13.15

- lens: US6091901A/example-5
- source: US6091901A
- example: Example 5 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.84 to 135.8
- f_number: 4.6 to 13.15
- half_field_deg: 30.9 to 7.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
28.84 to 135.8 mm at f/4.6 to 13.15, with a half field of 30.9 to 7.25 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.6 | 30.9 | 1.75 | 3 | 13.96 | 5.98657 |
| 2 | 135.8 | 13.15 | 7.25 | 26.34 | 12.74 | 2 | 66.80369 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -143.524 | 1.2 | 1.64782 / 32.8 | element 1 |
| 2 | 18.666 | 0.62 | air |  |
| 3 | 19.553 | 4.14 | 1.64957 / 57.6 | element 2 |
| 4 | -86.519 | d4 | air |  |
| 5 | -141.63 | 1 | 1.881 / 41 | element 3 |
| 6 | 30.085 | 1.8 | 1.847 / 23.8 | element 4 |
| 7 | 227.813 | 1.58 | air |  |
| 8 | 15.708 | 2.15 | 1.59073 / 38.9 | element 5 |
| 9 | 149.99 | 0.59 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -33.937 | 1 | 1.85167 / 25.3 | element 6, asphere |
| 12 | 62.519 | 2.04 | air |  |
| 13 | 51.161 | 5 | 1.487 / 70.4 | element 7 |
| 14 | -9.26 | d14 | air | asphere |
| 15 | -12.886 | 1.75 | 1.69394 / 55.6 | element 8 |
| 16 | 100.387 | d16 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 11.677 | -1.3037E-04 | -2.1288E-06 | 9.885E-08 | -3.4649E-09 |
| 14 | 0 | 7.116E-05 | 2.7998E-07 | -3.9509E-09 | 2.2035E-10 |
| 16 | 0 | -7.1277E-05 | 2.2242E-07 | -7.1353E-10 | 7.2242E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 135.8 | mm | 0.543 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints r11 = 33.937. The minus sign is lost: with -33.937 both printed focal lengths
  follow and the light comes to a focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
