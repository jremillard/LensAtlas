# All-round camera, middle picture through lenses

- lens: US7408703B2/example-2-lenses
- source: US7408703B2
- example: Example 2, table 4 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.8
- f_number: 2.0
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a camera that sees the whole half space. Lenses in the hole of the second mirror see the
middle, up to 25 degrees off the axis. The camera lens behind them is shared with the two mirrors
that make the ring picture around it. By Matsushita Electric Industrial Co., Ltd., from the patent
"Wide-angle imaging optical system and wide-angle imaging apparatus surveillance imaging apparatus
vehicle-mounted imaging apparatus and projection apparatus using the wide-angle imaging optical
system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.519 | 0.6 | 1.6727 / 32.2 | element 1 |
| 2 | -17.248 | 0.75 | air |  |
| 3 | 25.568 | 0.6 | 1.72825 / 28.3 | element 2 |
| 4 | 2.451 | 0.45 | air |  |
| 5 | 16.328 | 1.13 | 1.5168 / 64.2 | element 3 |
| 6 | -10.878 | 5.1 | air |  |
| 7 | 9.947 | 3.02 | 1.56883 / 56 | element 4 |
| 8 | -8.364 | 1.13 | air |  |
| 9 | infinity | 13.82 | air |  |
| 10 | infinity | 0.38 | air | stop |
| 11 | -2.662 | 2.87 | 1.84665 / 23.8 | element 5 |
| 12 | 3.76 | 1.52 | 1.72916 / 54.7 | cemented, element 6 |
| 13 | -4.125 | 0.08 | air |  |
| 14 | 5.822 | 0.94 | 1.72916 / 54.7 | element 7 |
| 15 | 737.67 | 0.08 | air |  |
| 16 | 3.017 | 1.13 | 1.72916 / 54.7 | element 8 |
| 17 | 6.441 | 0.38 | air |  |
| 18 | infinity | 2 | 1.5168 / 64.2 | plane plate |
| 19 | infinity | 1.0488 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 0.8 | mm | 0.0096 | printed | Example 2, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface numbers of the patent: b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15,
  b16, b17, b18, b19.
- The image distance is not printed. The paraxial focus of the mirrors lies 1.11 mm, that of the
  lenses 1.05 mm behind the last surface; both make their picture on one sensor.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
