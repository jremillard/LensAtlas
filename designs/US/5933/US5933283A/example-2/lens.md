# Zoom lens, 11 elements, 1 to 10 mm, f/1.85 to 2.52

- lens: US5933283A/example-2
- source: US5933283A
- example: Example 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.85 to 2.52
- half_field_deg: 30.85 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 1 to 10 mm at f/1.85 to 2.52, with a half field of 30.85 to 3.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.17 | 2.55 | 1.34 | 0.8597684 |
| 2 | 3.4 | not given | not given | 1.68 | 1.05 | 0.5 | 1.688845 |
| 3 | 10 | 2.52 | 3.4 | 2.6 | 0.12 | 1.34 | 0.8655466 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.944 | 0.17 | 1.846659 / 23.8 | element 1 |
| 2 | 3.667 | 1.17 | 1.693501 / 53.2 | element 2 |
| 3 | -28.29 | 0.04 | air |  |
| 4 | 3.401 | 0.64 | 1.772499 / 49.6 | element 3 |
| 5 | 10.226 | d5 | air |  |
| 6 | 9.79 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 0.981 | 0.47 | air |  |
| 8 | -1.335 | 0.12 | 1.651597 / 58.5 | element 5 |
| 9 | 1.435 | 0.46 | 1.846659 / 23.8 | element 6 |
| 10 | -14.988 | d10 | air |  |
| 11 | 1.37 | 0.63 | 1.6691 / 55.4 | element 7, asphere |
| 12 | -25.678 | 0.17 | air |  |
| 13 | infinity | 0.2 | air | stop |
| 14 | 1.581 | 0.12 | 1.922862 / 20.9 | element 8 |
| 15 | 1.026 | d15 | air |  |
| 16 | 1.686 | 0.61 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -1.599 | 0.12 | 1.846659 / 23.8 | element 10 |
| 18 | -3.743 | 0.18 | air |  |
| 19 | infinity | 0.85 | 1.51633 / 64.2 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.02907 | 2.94146E-03 | -1.31196E-03 | 3.06659E-03 | -1.5057E-03 |
| 16 | -1.25939 | 2.11836E-02 | -6.67059E-02 | 1.96102E-01 | -1.69445E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 3.4 | mm | 0.0136 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C of surface 11 is printed as "-1.31196 - 03" and is -1.31196e-03.
- All lengths are in units of the shortest focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
