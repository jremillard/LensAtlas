# Lens with several focus positions, 8 elements, 124.12 to 123.76 mm, f/2.9

- lens: US6552857B2/embodiment-17
- source: US6552857B2
- example: Embodiment 17, in text.md
- type: lens with several focus positions
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 124.12 to 123.76
- f_number: 2.9
- half_field_deg: 15.52 to 15.36
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 8 elements with spherical surfaces only. The focal length is 124.12 to 123.76 mm at f/2.9,
with a half field of 15.52 to 15.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 124.12 | 2.9 | 15.52 | 15.05 | 29.1 | 3.02 | 58.974609 |
| 2 | 123.56 | 2.9 | 15.68 | 15.05 | 9.75 | 5.79 | 75.519665 |
| 3 | 123.76 | 2.9 | 15.36 | 6.42 | 29.1 | 3.02 | 58.984656 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.993 | 7.61 | 1.5924 / 68.3 | element 1 |
| 2 | -210.005 | 5.49 | air |  |
| 3 | 63.688 | 6 | 1.5924 / 68.3 | element 2 |
| 4 | 100.064 | 4.72 | air |  |
| 5 | -79.098 | 2.68 | 1.62973 / 40.2 | element 3 |
| 6 | 95.308 | d6 | air |  |
| 7 | infinity | 1.48 | air | stop |
| 8 | -2042.561 | 1.5 | 1.57024 / 40.9 | element 4 |
| 9 | 79.641 | 5.13 | air |  |
| 10 | -63.539 | 3.5 | 1.7725 / 49.6 | element 5 |
| 11 | -51.847 | 0.1 | air |  |
| 12 | 77.423 | 6.23 | 1.5924 / 68.3 | element 6 |
| 13 | -79.423 | d13 | air |  |
| 14 | -152.006 | 4.72 | 1.7725 / 49.6 | element 7 |
| 15 | -46.354 | d15 | air |  |
| 16 | -39.317 | 1.7 | 1.61641 / 46.2 | element 8 |
| 17 | 1037.828 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 124.12 | mm | 0.496 | printed | lens table of Embodiment 17 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 58.99 | mm | 0.236 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 123.56 | mm | 0.494 | printed | lens table of Embodiment 17 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 75.54 | mm | 0.302 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 123.76 | mm | 0.495 | printed | lens table of Embodiment 17 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59 | mm | 0.236 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 1.48 mm in front of surface 7 of the patent. It has its own row here,
  surface 7, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d6, is 1.48 mm shorter than printed.
