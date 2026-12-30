# Zoom lens, 5 elements, 39.33 to 115.8 mm, f/6 to 13.6

- lens: US6785058B2/embodiment-1
- source: US6785058B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 115.8
- f_number: 6 to 13.6
- half_field_deg: 27.8 to 10.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 39.33 to 115.8 mm at f/6 to 13.6, with a half field of 27.8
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
| 1 | 39.33 | 6 | 27.8 | 15.68 | 9.07 |
| 2 | 50 | 6.9 | 22.6 | 11.52 | 18.63 |
| 3 | 115.8 | 13.6 | 10.5 | 2.8 | 77.61 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.031 | 2 | 1.51633 / 64.1 | element 1 |
| 2 | 31.848 | 1.26 | air |  |
| 3 | -63.839 | 1.3 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 51.813 | 4.99 | air |  |
| 5 | -1021.339 | 2.3 | 1.60311 / 60.7 | element 3 |
| 6 | -14.45 | d6 | air |  |
| 7 | -50.021 | 3.17 | 1.58547 / 29.9 | element 4, asphere |
| 8 | -21.35 | 3.63 | air |  |
| 9 | -11.137 | 1.2 | 1.7859 / 44.2 | element 5 |
| 10 | -58.017 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | -1.0484E-04 | -4.1969E-07 | 0 |
| 7 | -1 | 5.7535E-05 | 2.6388E-08 | 3.6776E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.07 | mm | 0.23598 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 18.63 | mm | 0.3 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 115.8 | mm | 0.463 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 77.61 | mm | 0.6948 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands 1.00 mm behind surface 6 (said for the first embodiment).
- The table was read by an AI from the text of the patent and traced before it was taken.
