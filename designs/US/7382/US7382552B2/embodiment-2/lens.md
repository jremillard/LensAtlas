# Zoom lens, 6 elements, 74.7 to 142 mm

- lens: US7382552B2/embodiment-2
- source: US7382552B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 74.7 to 142
- magnification: -3.2371 to -1.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom optical system". It has 6 elements and
one aspheric surface. The focal length is 74.7 to 142 mm. It is used at a magnification of -3.2371
to -1.69. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Aperture: 40 mm diameter at the stop.
- Field: object heights up to 8.89.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -240, not a plane.

| position | focal length | object distance | magnification | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 74.7 | 52.4229 | -3.2371 | 8.9516 | 0.9779 | 77.5306 |
| 2 | 91.5252 | 48.4852 | -2.6242 | 31.7698 | 0.1 | 59.5279 |
| 3 | 108.35 | 45.9646 | -2.212 | 44.2687 | 7.283 | 42.3667 |
| 4 | 125.175 | 45 | -1.9153 | 51 | 17.9537 | 25.9293 |
| 5 | 142 | 45.8383 | -1.69 | 54.6467 | 29.398 | 10 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.8622 | 4.4467 | 1.676808 / 40.9032 | element 1 |
| 2 | -708.8428 | 0.5862 | air |  |
| 3 | 35.4807 | 3.1865 | 1.709598 / 29.6932 | element 2 |
| 4 | 25.1107 | d4 | air |  |
| 5 | -20.0291 | 6.3603 | 1.75163 / 31.3834 | element 3 |
| 6 | 1734.7302 | 2.4873 | air |  |
| 7 | -432.9913 | 8.7024 | 1.565048 / 63.5961 | element 4 |
| 8 | -35.7122 | 0.1 | air |  |
| 9 | -78.9883 | 8.6282 | 1.48749 / 70.4058 | element 5 |
| 10 | -32.4309 | d10 | air |  |
| 11 | 179.6767 | 5.6195 | 1.602739 / 61.267 | element 6 |
| 12 | -151.5641 | d12 | air | asphere |
| 13 | infinity | 240 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 5.5239E-07 | 1.94218E-11 | 2.1561E-13 | -1.7571E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 74.7 | mm | 0.299 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 91.5252 | mm | 0.366 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 108.35 | mm | 0.433 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 125.175 | mm | 0.501 | printed | lens table of Embodiment 2 in text.md |
| f_5 | focal length | position 5 | 142 | mm | 0.568 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The object is the small display of a projector. The image is 240 mm behind the stop, on a curved
  surface, where a mirror optics takes it over. The magnification is calculated.
