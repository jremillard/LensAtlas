# Wide-angle lens, 8 elements, 15.45 mm, f/4.1

- lens: US7843651B2/embodiment-1
- source: US7843651B2
- example: Embodiment 1, table 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 15.45 to 15.623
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
| 1 | 15.45 | 4.1 | 42.96 | 5.19 | 37.49 | infinity |
| 2 | 15.623 | 4.3 | 42.96 | 4.57 | 39.83 | 100.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.044 | 1.8 | 1.80400 / 46.6 | element 1 |
| 2 | 13.372 | 0.18 | 1.52972 / 42.7 | resin layer |
| 3 | 10.544 | 7.16 | air | asphere |
| 4 | 27.64 | 3.18 | 1.62004 / 36.3 | element 2 |
| 5 | 103.429 | 6.11 | air |  |
| 6 | 35.873 | 1.5 | 1.83481 / 42.7 | element 3 |
| 7 | 8.694 | 2.78 | air |  |
| 8 | 14.071 | 4.78 | 1.69895 / 30.1 | element 4 |
| 9 | -8.787 | 1.63 | 1.80400 / 46.6 | element 5 |
| 10 | -48.476 | d10 | air |  |
| 11 | -42.598 | 1.31 | 1.80518 / 25.4 | element 6 |
| 12 | 17.149 | 3.51 | 1.49700 / 81.6 | element 7 |
| 13 | -12.075 | 0.76 | air |  |
| 14 | 195.173 | 1.93 | 1.48749 / 70.2 | element 8 |
| 15 | -17.739 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | 2.64942E-05 | 1.0204E-07 | -6.9952E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | lens table of Embodiment 1, table 1 in text.md |
| m | magnification | position 2 | -0.142 |  | 0.003 | printed | table 1 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies in the changing space in front of surface 11. Its place there is not printed, so it
  is put on surface 11.
- The object distance and the focal length of position 2 are calculated from the printed spaces and
  the printed back focus. The printed magnification follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
