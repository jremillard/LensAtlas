# Wide-angle lens, 8 elements, 15.45 mm, f/4.1

- lens: US7843651B2/embodiment-6
- source: US7843651B2
- example: Embodiment 6, table 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 15.45 to 15.714
- f_number: 4.1 to 4.3
- half_field_deg: 43.05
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
| 1 | 15.45 | 4.1 | 43.05 | 3.61 | 36.82 | infinity |
| 2 | 15.714 | 4.3 | 43.05 | 3.04 | 39.25 | 102.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.992 | 1.8 | 1.80400 / 46.6 | element 1 |
| 2 | 16.57 | 0.3 | 1.52972 / 42.7 | resin layer |
| 3 | 13.219 | 9.93 | air | asphere |
| 4 | 47.979 | 3.09 | 1.69895 / 30.1 | element 2 |
| 5 | -300 | 4.78 | air |  |
| 6 | 28.417 | 1.5 | 1.80400 / 46.6 | element 3 |
| 7 | 7.561 | 2.18 | air |  |
| 8 | 11.592 | 5.84 | 1.68893 / 31.1 | element 4 |
| 9 | -8.378 | 1.2 | 1.80400 / 46.6 | element 5 |
| 10 | -141.137 | d10 | air |  |
| 11 | -33.296 | 1.2 | 1.80518 / 25.4 | element 6 |
| 12 | 17.252 | 4.2 | 1.49700 / 81.6 | element 7 |
| 13 | -10.47 | 0.5 | air |  |
| 14 | 175.318 | 2.36 | 1.48749 / 70.2 | element 8 |
| 15 | -17.054 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | 5.0565E-06 | -4.068E-08 | 1.373E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | lens table of Embodiment 6, table 6 in text.md |
| m | magnification | position 2 | -0.142 |  | 0.003 | printed | table 6 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies in the changing space in front of surface 11. Its place there is not printed, so it
  is put on surface 11.
- The object distance and the focal length of position 2 are calculated from the printed spaces and
  the printed back focus. The printed magnification follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
