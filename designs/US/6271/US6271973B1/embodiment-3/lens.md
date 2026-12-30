# Zoom lens, 7 elements, 39.9 to 114 mm, f/5.57 to 12.01

- lens: US6271973B1/embodiment-3
- source: US6271973B1
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39.9 to 114
- f_number: 5.57 to 12.01
- half_field_deg: 27.615 to 10.47
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 39.9 to 114 mm at f/5.57 to 12.01, with a half
field of 27.615 to 10.47 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.9 | 5.57 | 27.615 | 1.3 | 12.5706 | 11.329 |
| 2 | 68.3242 | 8.63 | 16.95 | 5.0302 | 6.3589 | 30.5499 |
| 3 | 81.6616 | 9.79 | 14.375 | 6.8484 | 4.579 | 38.671 |
| 4 | 114 | 12.01 | 10.47 | 10.993 | 1.3 | 56.4039 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.6382 | 2.7 | 1.497 / 81.61 | element 1 |
| 2 | -42.2 | 0.8 | 1.74077 / 27.76 | element 2 |
| 3 | -97.4668 | d3 | air |  |
| 4 | -14.9901 | 0.8 | 1.8042 / 46.51 | element 3 |
| 5 | -111.282 | 2 | 1.69895 / 30.05 | element 4 |
| 6 | -50.5754 | 2.6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 36.8153 | 1.95 | 1.5145 / 63.05 | element 5 |
| 9 | -13.7793 | d9 | air | asphere |
| 10 | -226.0555 | 2.55 | 1.58518 / 30.24 | element 6, asphere |
| 11 | -33.956 | 3.9 | air |  |
| 12 | -9.4514 | 1 | 1.8042 / 46.51 | element 7 |
| 13 | -49.3729 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -2.2267 | -3.5033E-05 | 1.2629E-06 | -8.047E-08 | 2.1608E-09 |
| 10 | -10 | 1.0203E-04 | 2.2804E-07 | 7.2312E-09 | 1.5148E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.9 | mm | 0.16 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.329 | mm | 0.2394 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 68.3242 | mm | 0.273 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.5499 | mm | 0.4099452 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 81.6616 | mm | 0.327 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 38.671 | mm | 0.4899696 | printed | Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 114 | mm | 0.456 | printed | Embodiment 3 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 56.4039 | mm | 0.684 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the second image distance is printed 31.5499; the lens gives 30.548, so 30.5499 is
  meant.
- The table was read by an AI from the text of the patent and traced before it was taken.
