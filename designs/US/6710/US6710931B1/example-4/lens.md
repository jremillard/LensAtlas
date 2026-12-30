# Zoom lens, 10 elements, 28.9 to 86.89 mm, f/3.98 to 5.88

- lens: US6710931B1/example-4
- source: US6710931B1
- example: Example 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 86.89
- f_number: 3.98 to 5.88
- half_field_deg: 36.8 to 14
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, and image pickup apparatus and
image projection apparatus using the same". It has 10 elements and 1 aspheric surface. The focal
length is 28.9 to 86.89 mm at f/3.98 to 5.88, with a half field of 36.8 to 14 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d19 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.98 | 36.8 | 35.7 | 1.68 | 15.37 | 0 | 38.90049 |
| 2 | 50.08 | not given | not given | 13.01 | 8.12 | 8.93 | 12.75 | 38.9176 |
| 3 | 86.89 | 5.88 | 14 | 0.99 | 14.99 | 2.05 | 36.95 | 38.93743 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.859 | 1.8 | 1.622992 / 58.2 | element 1 |
| 2 | 18.85 | 8.98 | air |  |
| 3 | -81.993 | 1.6 | 1.603112 / 60.6 | element 2 |
| 4 | 55.71 | 0.15 | air |  |
| 5 | 29.393 | 2.55 | 1.84666 / 23.8 | element 3 |
| 6 | 47.573 | d6 | air |  |
| 7 | 56.647 | 2.08 | 1.701536 / 41.2 | element 4 |
| 8 | -190.859 | 0.1 | air |  |
| 9 | 27.9 | 1 | 1.84666 / 23.8 | element 5 |
| 10 | 15.524 | 4.72 | 1.603112 / 60.6 | element 6 |
| 11 | -129.021 | d11 | air |  |
| 12 | infinity | 1.74 | air | stop |
| 13 | -81.635 | 0.8 | 1.6727 / 32.1 | element 7 |
| 14 | 14.073 | 2.61 | 1.805181 / 25.4 | element 8 |
| 15 | 48.771 | d15 | air |  |
| 16 | -139.337 | 1 | 1.58306 / 30.2 | element 9 |
| 17 | 264.589 | 0.66 | air | asphere |
| 18 | -163.311 | 2.45 | 1.51633 / 64.1 | element 10 |
| 19 | -27.55 | d19 | air |  |
| 20 | infinity | d20 | air | flare cutter, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 1.94921E-05 | 1.603327E-08 | 3.08711E-10 | -2.21116E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 50.08 | mm | 0.2 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 86.89 | mm | 0.348 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 19 is printed as -7.550 and taken as -27.55. Then all
  three printed focal lengths follow (28.91, 50.11 and 86.94 mm) and the image stays in place within
  0.04 mm; as printed the focal length is 9.9 mm.
- Surface 20 is a ring that cuts off stray light.
- The table was read by an AI from the text of the patent and traced before it was taken.
