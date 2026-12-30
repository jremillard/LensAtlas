# Wide-angle lens, 8 elements, 15.45 mm, f/4.1

- lens: US7843651B2/embodiment-4
- source: US7843651B2
- example: Embodiment 4, table 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 15.45 to 15.602
- f_number: 4.1 to 4.3
- half_field_deg: 42.97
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
| 1 | 15.45 | 4.1 | 42.97 | 4.28 | 37.32 | infinity |
| 2 | 15.602 | 4.3 | 42.97 | 3.69 | 39.61 | 102.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.507 | 1.8 | 1.80400 / 46.6 | element 1 |
| 2 | 13.73 | 0.18 | 1.52972 / 42.7 | resin layer |
| 3 | 10.831 | 9.71 | air | asphere |
| 4 | 24.183 | 3.54 | 1.62004 / 36.3 | element 2 |
| 5 | 159.532 | 4.29 | air |  |
| 6 | 45.796 | 1.5 | 1.83481 / 42.7 | element 3 |
| 7 | 8.282 | 2.62 | air |  |
| 8 | 13.404 | 4.62 | 1.69895 / 30.1 | element 4 |
| 9 | -8.351 | 1.2 | 1.80400 / 46.6 | element 5 |
| 10 | -41.893 | d10 | air |  |
| 11 | -30.605 | 1.67 | 1.80518 / 25.4 | element 6 |
| 12 | 17.021 | 3.88 | 1.49700 / 81.6 | element 7 |
| 13 | -10.971 | 0.5 | air |  |
| 14 | 157.825 | 2.22 | 1.48749 / 70.2 | element 8 |
| 15 | -18.246 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | 2.8895E-05 | 5.1674E-08 | -4.1668E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | lens table of Embodiment 4, table 4 in text.md |
| m | magnification | position 2 | -0.141 |  | 0.003 | printed | table 4 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies in the changing space in front of surface 11. Its place there is not printed, so it
  is put on surface 11.
- The object distance and the focal length of position 2 are calculated from the printed spaces and
  the printed back focus. The printed magnification follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
