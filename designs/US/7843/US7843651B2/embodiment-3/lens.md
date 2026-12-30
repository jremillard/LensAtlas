# Wide-angle lens, 8 elements, 15.45 mm, f/4.1

- lens: US7843651B2/embodiment-3
- source: US7843651B2
- example: Embodiment 3, table 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 15.45 to 15.585
- f_number: 4.1 to 4.3
- half_field_deg: 42.96
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for single-lens reflex cameras by Hoya (Pentax) from the patent "Wide-angle lens
system". It has 8 elements in three groups. For close focus the groups in front of the stop and
behind it move forward by different amounts.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d15 | object distance |
|---|---|---|---|---|---|---|
| 1 | 15.45 | 4.1 | 42.96 | 4.46 | 37.5 | infinity |
| 2 | 15.585 | 4.3 | 42.96 | 3.87 | 39.78 | 101 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.58 | 1.8 | 1.80400 / 46.6 | element 1 |
| 2 | 13.73 | 0.18 | 1.52972 / 42.7 | resin layer |
| 3 | 10.829 | 9.39 | air | asphere |
| 4 | 26.117 | 3.39 | 1.62004 / 36.3 | element 2 |
| 5 | 143.44 | 4.91 | air |  |
| 6 | 39.274 | 1.5 | 1.83481 / 42.7 | element 3 |
| 7 | 8.369 | 2.85 | air |  |
| 8 | 13.553 | 4.39 | 1.69895 / 30.1 | element 4 |
| 9 | -8.287 | 1.2 | 1.80400 / 46.6 | element 5 |
| 10 | -43.58 | d10 | air |  |
| 11 | -30.549 | 1.62 | 1.80518 / 25.4 | element 6 |
| 12 | 17.04 | 3.65 | 1.49700 / 81.6 | element 7 |
| 13 | -10.875 | 0.52 | air |  |
| 14 | 139.65 | 1.96 | 1.48749 / 70.2 | element 8 |
| 15 | -18.907 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | 2.7663E-05 | 7.0178E-08 | -4.6659E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | lens table of Embodiment 3, table 3 in text.md |
| m | magnification | position 2 | -0.141 |  | 0.003 | printed | table 3 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies in the changing space in front of surface 11. Its place there is not printed, so it
  is put on surface 11.
- The object distance and the focal length of position 2 are calculated from the printed spaces and
  the printed back focus. The printed magnification follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
