# Wide-angle lens, 8 elements, 15.45 mm, f/4.1

- lens: US7843651B2/embodiment-8
- source: US7843651B2
- example: Embodiment 8, table 8, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 15.45 to 15.703
- f_number: 4.1 to 4.4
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | object distance |
|---|---|---|---|---|---|---|
| 1 | 15.45 | 4.1 | 43.05 | 3.58 | 36.82 | infinity |
| 2 | 15.703 | 4.4 | 43.05 | 3.06 | 39.28 | 100.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.956 | 1.8 | 1.80400 / 46.6 | element 1 |
| 2 | 14.683 | 5.19 | air | asphere |
| 3 | 34.196 | 3.71 | 1.72825 / 28.5 | element 2 |
| 4 | 151.703 | 8.76 | air |  |
| 5 | 20.983 | 1.5 | 1.83481 / 42.7 | element 3 |
| 6 | 7.368 | 2.64 | air |  |
| 7 | 12.276 | 5.57 | 1.68893 / 31.1 | element 4 |
| 8 | -7.794 | 1.2 | 1.80400 / 46.6 | element 5 |
| 9 | -153.334 | d9 | air |  |
| 10 | -36.275 | 1.26 | 1.80518 / 25.4 | element 6 |
| 11 | 17.436 | 4.09 | 1.49700 / 81.6 | element 7 |
| 12 | -9.777 | 0.5 | air |  |
| 13 | 124.043 | 2.26 | 1.48749 / 70.2 | element 8 |
| 14 | -20.178 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1 | 4.5031E-06 | -1.3514E-08 | 2.084E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | lens table of Embodiment 8, table 8 in text.md |
| m | magnification | position 2 | -0.141 |  | 0.003 | printed | table 8 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies in the changing space in front of surface 10. Its place there is not printed, so it
  is put on surface 10.
- The object distance and the focal length of position 2 are calculated from the printed spaces and
  the printed back focus. The printed magnification follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
