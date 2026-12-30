# Zoom lens, 5 elements, 39.33 to 115.8 mm, f/4.2 to 12.5

- lens: US6785058B2/embodiment-2
- source: US6785058B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 115.8
- f_number: 4.2 to 12.5
- half_field_deg: 27.8 to 10.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 39.33 to 115.8 mm at f/4.2 to 12.5, with a half field of 27.8
to 10.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.2 | 27.8 | 16.26 | 8.76 |
| 2 | 50 | 5.4 | 22.6 | 12.4 | 18.06 |
| 3 | 115.8 | 12.5 | 10.5 | 4.3 | 75.37 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.877 | 2.1 | 1.65844 / 50.9 | element 1 |
| 2 | 75.23 | 1.18 | air |  |
| 3 | -144.292 | 1.3 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 36.873 | 5.28 | air |  |
| 5 | -115.521 | 3 | 1.58913 / 61.2 | element 3 |
| 6 | -12.709 | d6 | air |  |
| 7 | -39.087 | 2.4 | 1.58547 / 29.9 | element 4, asphere |
| 8 | -24.449 | 4.2 | air | asphere |
| 9 | -12.46 | 1.4 | 1.7725 / 49.6 | element 5 |
| 10 | -70.131 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | -1.265E-04 | -6.5388E-07 | 0 |
| 7 | -1 | 8.2365E-05 | -9.1464E-08 | 2.159E-09 |
| 8 | -1 | 2.9086E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.76 | mm | 0.23598 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 18.06 | mm | 0.3 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 115.8 | mm | 0.463 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 75.37 | mm | 0.6948 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands behind surface 6.
- Away from the axis the picture is less sharp than in the other embodiments. `A6` of surface 7 is
  positive there and negative here, but the plus sign does not repair it fully, so the row was left
  as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
