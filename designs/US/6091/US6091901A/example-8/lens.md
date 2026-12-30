# Zoom lens, 8 elements, 31.32 to 147.43 mm, f/4.6 to 13.15

- lens: US6091901A/example-8
- source: US6091901A
- example: Example 8 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 31.32 to 147.43
- f_number: 4.6 to 13.15
- half_field_deg: 28.85 to 6.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
31.32 to 147.43 mm at f/4.6 to 13.15, with a half field of 28.85 to 6.7 degrees. The table gives 2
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
| 1 | 31.32 | 4.6 | 28.85 | 1.75 | 3 | 15.63 | 6.386414 |
| 2 | 147.43 | 13.15 | 6.7 | 27.5 | 13.89 | 2 | 70.41317 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -962.538 | 1.2 | 1.65344 / 32.4 | element 1 |
| 2 | 19.419 | 0.59 | air |  |
| 3 | 20.145 | 3.92 | 1.64503 / 57.8 | element 2 |
| 4 | -134.032 | d4 | air |  |
| 5 | -138.479 | 1 | 1.881 / 41 | element 3 |
| 6 | 30.274 | 1.83 | 1.847 / 23.8 | element 4 |
| 7 | 235.322 | 0.57 | air |  |
| 8 | 16.458 | 2.17 | 1.57941 / 40.6 | element 5 |
| 9 | 171.685 | 0.58 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -34.037 | 1 | 1.85802 / 27.7 | element 6, asphere |
| 12 | 51.207 | 2.03 | air |  |
| 13 | 48.447 | 5 | 1.487 / 70.4 | element 7 |
| 14 | -9.455 | d14 | air | asphere |
| 15 | -13.211 | 1.75 | 1.61258 / 59.5 | element 8 |
| 16 | 74.012 | d16 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 10.941 | -1.2579E-04 | -2.2857E-06 | 1.0563E-07 | -3.4672E-09 |
| 14 | 0 | 5.2044E-05 | 1.9721E-07 | -4.2315E-09 | 1.861E-10 |
| 16 | 0 | -6.6456E-05 | 1.9593E-07 | -6.6787E-10 | 7.5104E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.32 | mm | 0.125 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 147.43 | mm | 0.59 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints r3 = 28.145. It is read as 20.145: only this change of one digit gives both
  printed focal lengths, and the other examples have about 1 mm between r2 and r3.
- The text prints r5 = -.138.479; the first point is a scanning fault.
- The table was read by an AI from the text of the patent and traced before it was taken.
