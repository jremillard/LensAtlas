# Zoom projection lens for liquid crystal panels, f = 104.1 to 166.5 mm

- lens: US5926316A/example-2
- source: US5926316A
- example: example 2, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a projector with a liquid crystal panel, by Canon. A large single lens stands fixed
close to the panel; the smaller zoom part in front of it can be moved sideways and tilted a little,
which shifts the picture up or down on the screen. The table gives the lens without shift, from the
screen to the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d17 |
|---|---|---|---|---|---|---|
| 1 | 104.1 | 3.8 | 25.6 | 50.47 | 0 | 198 |
| 2 | 166.5 | 4.8 | 16.65 | 4.61 | 78.35 | 198 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.552 | 3.8 | 1.60311 / 60.7 |  |
| 2 | 51.599 | 9.47 | air |  |
| 3 | 546.693 | 3 | 1.60311 / 60.7 |  |
| 4 | 67.168 | 18.34 | air |  |
| 5 | 69.754 | 7.3 | 1.80518 / 25.4 |  |
| 6 | 103.771 | d6 | air |  |
| 7 | 132.689 | 7.3 | 1.58144 / 40.8 |  |
| 8 | -119.046 | 26.1 | air |  |
| 9 | -52.52 | 2.5 | 1.80518 / 25.4 |  |
| 10 | -190.633 | 16.44 | air |  |
| 11 | -247.16 | 3 | 1.76182 / 26.5 |  |
| 12 | 1274.621 | 4.04 | air |  |
| 13 | -138.731 | 7.5 | 1.60311 / 60.7 |  |
| 14 | -55.617 | 0.2 | air |  |
| 15 | 353.457 | 7.25 | 1.60311 / 60.7 |  |
| 16 | -134.818 | d16 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | 175.601 | 12 | 1.51633 / 64.2 |  |
| 19 | infinity | 16.15106 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 104.1 | mm | 0.416 | printed | example 2 in text.md |
| f_2 | focal length, position 2 | 2 | 166.5 | mm | 0.666 | printed | example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also gives a middle position: f = 130.1 mm, d6 = 26.01, d16 = 32.65, d17 = 198.00. It
  is left out here because its F-number and field are not printed; its focal length fits too.
- The image distance is not printed. For a far screen the image comes out 16.12 to 16.15 mm behind
  the last surface in all three positions.
- The shift and the tilt of the zoom part are described in the text, but without numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
