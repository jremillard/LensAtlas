# Zoom lens, embodiment 4

- lens: US5771123A/embodiment-4
- source: US5771123A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.2
- f_number: 1.65 to 2.45
- half_field_deg: 29.75 to 2.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having image stabilizing function".
It has 13 elements and 2 aspheric surfaces. The focal length is 1 to 12.2 mm at f/1.65 to 2.45, with
a half field of 29.75 to 2.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 29.75 | 0.19 | 4.08 | 1.88 | 1.26596 |
| 2 | 5.23 | not given | not given | 3.2 | 1.06 | 0.94 | 2.20353 |
| 3 | 12.2 | 2.45 | 2.7 | 4.05 | 0.21 | 1.88 | 1.266265 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.662 | 0.25 | 1.84666 / 23.8 | element 1 |
| 2 | 4.631 | 1 | 1.603112 / 60.7 | element 2 |
| 3 | -438.91 | 0.04 | air |  |
| 4 | 4.598 | 0.64 | 1.712995 / 53.8 | element 3 |
| 5 | 14.935 | d5 | air |  |
| 6 | 12.015 | 0.13 | 1.772499 / 49.6 | element 4 |
| 7 | 1.196 | 0.53 | air |  |
| 8 | -2.657 | 0.11 | 1.696797 / 56.5 | element 5 |
| 9 | 2.778 | 0.18 | air |  |
| 10 | 2.742 | 0.3 | 1.84666 / 23.8 | element 6 |
| 11 | 25.258 | d11 | air |  |
| 12 | infinity | 0.21 | air | stop |
| 13 | 4.246 | 0.8 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -2.073 | 0.13 | 1.834 / 37.2 | element 8 |
| 15 | -3.846 | 0.14 | air |  |
| 16 | infinity | 0.18 | 1.523 / 58.6 | element 9 |
| 17 | infinity | 0.66 | 1.4165 / 52.2 | element 10 |
| 18 | infinity | 0.18 | 1.523 / 58.6 | element 11 |
| 19 | infinity | d19 | air |  |
| 20 | 2.538 | 0.13 | 1.805181 / 25.4 | element 12 |
| 21 | 1.433 | 0.77 | 1.583126 / 59.4 | element 13 |
| 22 | -6.148 | 0.54 | air | asphere |
| 23 | infinity | 0.8 | 1.51633 / 64.2 | glass block |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -3.38534 | 6.0494E-04 | 6.23574E-04 | -7.45221E-04 | 3.68847E-04 |
| 22 | 5.05725 | 7.86776E-03 | 1.73954E-03 | -1.76403E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 5.23 | mm | 0.0209 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 12.2 | mm | 0.0488 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end. The three plane plates behind the
  stop are the variable-angle prism that steadies the picture; it is drawn with parallel faces.
- The table was read by an AI from the text of the patent and traced before it was taken.
