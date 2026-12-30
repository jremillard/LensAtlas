# Lens with several focus positions, 8 elements, 119.2 to 120 mm, f/2.9

- lens: US6552857B2/embodiment-6
- source: US6552857B2
- example: Embodiment 6 in text.md
- type: lens with several focus positions
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 119.2 to 120
- f_number: 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 8 elements with spherical surfaces only. The focal length is 119.2 to 120 mm at f/2.9. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 8.54 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d12 | d14 | d16 |
|---|---|---|---|---|---|
| 1 | 120 | 2.9 | 18.09 | 3.13 | 57.01 |
| 2 | 119.2 | 2.9 | 2.94 | 5.76 | 69.53 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.465 | 7.36 | 1.48497 / 70.2 | element 1 |
| 2 | -1274.2 | 0.1 | air |  |
| 3 | 44.736 | 7.13 | 1.56907 / 71.3 | element 2 |
| 4 | 228.248 | 1.98 | air |  |
| 5 | -14530.447 | 2 | 1.59551 / 39.2 | element 3 |
| 6 | 45.865 | 16.65 | air |  |
| 7 | -58.149 | 2 | 1.5569 / 48.6 | element 4 |
| 8 | 64.115 | 4.27 | air |  |
| 9 | -64.665 | 3.02 | 1.7725 / 49.6 | element 5 |
| 10 | -47.726 | 0.1 | air |  |
| 11 | 69.77 | 7.17 | 1.618 / 63.4 | element 6 |
| 12 | -76.074 | d12 | air |  |
| 13 | -86.793 | 5.3 | 1.6968 / 55.5 | element 7 |
| 14 | -38.312 | d14 | air |  |
| 15 | -33.707 | 2 | 1.57135 / 53 | element 8 |
| 16 | -247.683 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 120 | mm | 0.48 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 57.01 | mm | 0.72 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 119.2 | mm | 0.477 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.53 | mm | 0.7152 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- r6 is printed as 45.685 and was read as 45.865 (two digits exchanged): only then do both focal
  lengths and both back focus distances agree, to 0.05 %.
- Position 1 is the normal setting, position 2 the soft-focus setting.
- The table was read by an AI from the text of the patent and traced before it was taken.
