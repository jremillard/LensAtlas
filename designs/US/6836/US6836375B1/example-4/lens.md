# Zoom lens, 6 elements, 6.15 to 11.7 mm, f/2.88 to 3.82

- lens: US6836375B1/example-4
- source: US6836375B1
- example: Example 4 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.15 to 11.7
- f_number: 2.88 to 3.82
- half_field_deg: 28.55 to 16
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 6 elements and 3 aspheric surfaces. The focal length is 6.15 to 11.7 mm at
f/2.88 to 3.82, with a half field of 28.55 to 16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.15 | 2.88 | 28.55 | 11.9 | 7 | 0.9364119 |
| 2 | 8.9294 | not given | not given | 5.68 | 9.21 | 0.9378843 |
| 3 | 11.7 | 3.82 | 16 | 2.41 | 11.42 | 0.9390616 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.919 | 1.2 | 1.80238 / 40.8 | element 1 |
| 2 | 4.64 | 1.77 | air | asphere |
| 3 | 8.644 | 1.6 | 1.84666 / 23.9 | element 2 |
| 4 | 28.423 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4.678 | 2 | 1.7433 / 49.3 | element 3, asphere |
| 7 | -23.27 | 0.2 | air |  |
| 8 | 50.188 | 0.7 | 1.83243 / 23.9 | element 4 |
| 9 | 4.903 | 2.23 | air | asphere |
| 10 | -21.808 | 1.3 | 1.48749 / 70.2 | element 5 |
| 11 | -6.667 | d11 | air |  |
| 12 | infinity | 2.5 | 1.51633 / 64.1 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.53353 | 2.352E-03 | -5.95169E-05 | 1.51868E-06 | -1.98968E-08 |
| 6 | -0.111463 | -2.32037E-05 | -1.813608E-05 | -6.5667E-06 | 3.46007E-07 |
| 9 | 0 | 2.55172E-03 | 3.35101E-04 | -1.01723E-04 | 1.13252E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.15 | mm | 0.0246 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 11.7 | mm | 0.0468 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric term A6 of surface 6 is printed as "-1.813608-05"; it is read as -1.813608E-05.
- The table was read by an AI from the text of the patent and traced before it was taken.
