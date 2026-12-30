# Zoom lens, 6 elements, 6.5 to 13 mm, f/2.8 to 3.2

- lens: US4999007A/embodiment-3
- source: US4999007A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 13
- f_number: 2.8 to 3.2
- half_field_deg: 33 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 6 elements
and 1 aspheric surface. The focal length is 6.5 to 13 mm at f/2.8 to 3.2, with a half field of 33 to
17.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d5 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.5 | 2.8 | 33 | 32.171 | 4.12 | 13.62142 |
| 2 | 8.5 | not given | not given | 18.876 | 3.16 | 14.58132 |
| 3 | 13 | 3.2 | 17.5 | 5 | 1 | 16.74097 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.0559 | 2.1752 | 1.6779 / 55.33 | element 1 |
| 2 | 12.5083 | 6.0503 | air |  |
| 3 | 11.7655 | 2.279 | 1.69895 / 30.12 | element 2 |
| 4 | 10.3647 | d4 | air | asphere |
| 5 | infinity | d5 | air | stop |
| 6 | 9.3732 | 1.9346 | 1.697 / 48.51 | element 3 |
| 7 | 536.7007 | 2.1171 | air |  |
| 8 | -8.4278 | 1.763 | 1.69895 / 30.12 | element 4 |
| 9 | 12.9798 | 0.7974 | air |  |
| 10 | 84.0854 | 1.5599 | 1.6779 / 55.33 | element 5 |
| 11 | -12.061 | 0.2482 | air |  |
| 12 | 65.4025 | 1.5787 | 1.6779 / 55.33 | element 6 |
| 13 | -11.8216 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -6.2284E-05 | 4.4367E-07 | -1.0183E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.026 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 8.5 | mm | 0.034 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The list of aspheric terms names the first surface, the lens table and the text mark surface 4.
  Surface 4 is right: there the main ray to the corner passes at a height of 8.03 mm, where the
  terms give a departure of 0.32 mm, the printed 0.080 times the image height of 4 mm; and the image
  height comes out as 4.12 mm.
- F-number and field of the middle position are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
