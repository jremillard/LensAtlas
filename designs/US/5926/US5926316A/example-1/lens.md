# Zoom projection lens for liquid crystal panels, f = 104.02 to 166.44 mm

- lens: US5926316A/example-1
- source: US5926316A
- example: example 1, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.55
- reading: AI

## Description

A zoom lens for a projector with a liquid crystal panel, by Canon. A large single lens stands fixed
close to the panel; the smaller zoom part in front of it can be moved sideways and tilted a little,
which shifts the picture up or down on the screen. The table gives the lens without shift, from the
screen to the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 550 nm (green), see the notes. The Abbe number is that of the d line.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d17 |
|---|---|---|---|---|---|
| 1 | 104.02 | 3.8 | 25.6 | 54.65 | 95 |
| 2 | 166.44 | 4.8 | 16.65 | 0.19 | 137.73 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1929.596 | 3.85 | 1.66966 / 48.3 |  |
| 2 | 64.554 | 19.97 | air |  |
| 3 | 78.744 | 4.2 | 1.81185 / 25.4 |  |
| 4 | 115.892 | d4 | air |  |
| 5 | infinity | 0.5 | air | aperture stop |
| 6 | 138.97 | 6.5 | 1.69948 / 55.5 |  |
| 7 | -163.844 | 0.2 | air |  |
| 8 | 52.603 | 6.1 | 1.69948 / 55.5 |  |
| 9 | 193.05 | 0.2 | air |  |
| 10 | 64.648 | 11.32 | 1.65175 / 33.8 |  |
| 11 | 40.488 | 4.81 | air |  |
| 12 | -89.532 | 10 | 1.73365 / 28.5 |  |
| 13 | 60.51 | 5.47 | air |  |
| 14 | -56.603 | 6.36 | 1.60524 / 60.7 |  |
| 15 | -43.074 | 0.16 | air |  |
| 16 | 222.053 | 5.6 | 1.51805 / 64.2 |  |
| 17 | -134.791 | d17 | air |  |
| 18 | 186.863 | 19 | 1.51805 / 64.2 |  |
| 19 | -167.457 | 12.4323 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 104.02 | mm | 0.416 | printed | example 1 in text.md |
| f_2 | focal length, position 2 | 2 | 166.44 | mm | 0.666 | printed | example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also gives a middle position: f = 130.03 mm, d4 = 25.61, d17 = 112.80. It is left out
  here because its F-number and field are not printed; its focal length fits too.
- The image distance is not printed. For a far screen the image comes out 12.43 to 12.43 mm behind
  the last surface in all three positions.
- The shift and the tilt of the zoom part are described in the text, but without numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent does not say for which light it is. All 7 glasses are in the glass catalogs with
  this index at 550 nm (green), none at the d line: 1.51805 is the glass with 1.51633 at the d line.
