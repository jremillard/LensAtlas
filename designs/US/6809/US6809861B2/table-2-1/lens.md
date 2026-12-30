# Zoom lighting system for fluorescence with its own end unit, f = 5.7 to 39.5 mm

- lens: US6809861B2/table-2-1
- source: US6809861B2
- example: Table 2-1
- type: microscope illuminator
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.73 to 39.5
- wavelength_um: 0.48
- reading: AI

## Description

From a stereo microscope for fluorescence by Olympus. A separate zoom system brings the exciting
light to the sample, so that the light does not disturb the observation. In use the light runs from
the lamp, on the right side of the table, to the left.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for 480 nm, the color of the exciting light. The Abbe number is for the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14.5 from surface 1. It is the entrance pupil of the end unit.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d10 | magnification |
|---|---|---|---|---|
| 1 | 5.73 | 34.59 | 84.183 | 0.20833 |
| 2 | 29.94 | 78.559 | 40.214 | 0.08696 |
| 3 | 39.5 | 114.231 | 4.542 | 0.03984 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11 | 1.52236 / 64.14 | prism |
| 2 | infinity | 11 | 1.52236 / 64.14 | prism, mirror surface, unfolded |
| 3 | infinity | 0.7 | air |  |
| 4 | 26.279 | 5 | 1.49267 / 70.23 |  |
| 5 | 50.943 | d5 | air |  |
| 6 | 59.166 | 3.5 | 1.49267 / 70.23 |  |
| 7 | -86.083 | 0.5 | air |  |
| 8 | 74.151 | 6.3 | 1.49267 / 70.23 |  |
| 9 | -19.074 | 3 | 1.60711 / 39.21 |  |
| 10 | -91.845 | d10 | air |  |
| 11 | -13.205 | 4 | 1.52236 / 64.14 |  |
| 12 | -10.234 | 23.3 | air |  |
| 13 | infinity | 18.412 | air |  |
| 14 | -31.135 | 3.5 | 1.52236 / 64.14 |  |
| 15 | -15.113 | 32.015 | air |  |
| 16 | infinity | 10 | 1.52236 / 64.14 |  |
| 17 | infinity | 10 | 1.52236 / 64.14 |  |
| 18 | infinity | 15 | air |  |
| 19 | 57.9 | 3 | 1.60711 / 39.21 |  |
| 20 | 34.04 | 46.359 | air |  |
| 21 | -24.498 | 6 | 1.52236 / 64.14 |  |
| 22 | -20.741 | 17.715 | air |  |
| 23 | infinity | 4 | 1.52967 / 69 |  |
| 24 | infinity | 0.6 | air |  |
| 25 | infinity | 4 | 1.52967 / 69 |  |
| 26 | infinity | 8 | air |  |
| 27 | -30.1125 | 3 | 1.61799 / 39.29 |  |
| 28 | 57.8565 | 3.5 | air |  |
| 29 | 112.8286 | 15.9968 | 1.52802 / 64.14 |  |
| 30 | -29.8272 | 0.3 | air |  |
| 31 | 33.6183 | 9.6778 | 1.49752 / 70.23 |  |
| 32 | 76.0179 | 0.2 | air |  |
| 33 | 17.5066 | 12.9515 | 1.80953 / 50 | asphere |
| 34 | 47.0729 | 14.2 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 33 | -0.3326 | -4.0808E-06 | 2.5421E-08 | -5.4149E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.73 | mm | 0.0229 | printed | below the table |
| f_2 | focal length | position 2 | 29.94 | mm | 0.12 | printed | below the table |
| f_3 | focal length | position 3 | 39.5 | mm | 0.158 | printed | below the table |
| magnification_1 | magnification | position 1, one divided by the printed one | 0.20833 |  | 0.002 | printed | below the table |
| magnification_2 | magnification | position 2, one divided by the printed one | 0.08696 |  | 0.002 | printed | below the table |
| magnification_3 | magnification | position 3, one divided by the printed one | 0.03984 |  | 0.002 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The arc of the lamp stands 14.2 mm behind the last lens. The patent prints the magnifications 4.8,
  11.5 and 25.1 from the lamp to the object. The table gives 4.777, 11.477 and 25.099.
- The table was read by an AI from the text of the patent and traced before it was taken.
