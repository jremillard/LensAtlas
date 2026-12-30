# Zoom lighting system for fluorescence, f = 5.1 to 78 mm

- lens: US6809861B2/table-1-1-illumination
- source: US6809861B2
- example: Table 1-1, surfaces 16 to 43
- type: microscope illuminator
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 77.81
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

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d3 | d4 | d42 |
|---|---|---|---|---|
| 1 | 5.14 | 43.12143 | 120.32981 | 15.375 |
| 2 | 40.76 | 124.52958 | 38.92167 | 16.934 |
| 3 | 77.81 | 154.62861 | 8.82263 | 17.234 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.644 | 4 | 1.49267 / 70.23 |  |
| 2 | infinity | 24.7 | air |  |
| 3 | infinity | d3 | air |  |
| 4 | infinity | 5 | 1.49267 / 70.23 |  |
| 5 | -53.984 | 2 | air |  |
| 6 | 53.984 | 5 | 1.49267 / 70.23 |  |
| 7 | infinity | d4 | air |  |
| 8 | infinity | 6 | 1.52955 / 59.89 |  |
| 9 | infinity | 8 | air |  |
| 10 | infinity | 3.5 | 1.49267 / 70.23 |  |
| 11 | -17.93 | 28 | air |  |
| 12 | 37.291 | 3.5 | 1.49267 / 70.23 |  |
| 13 | -51.881 | 68.688 | air |  |
| 14 | -28.981 | 6 | 1.52236 / 64.14 |  |
| 15 | -20.981 | 8.7 | air |  |
| 16 | infinity | 4 | 1.52967 / 69 |  |
| 17 | infinity | 0.6 | air |  |
| 18 | infinity | 4 | 1.52967 / 69 |  |
| 19 | infinity | 8 | air |  |
| 20 | -30.1125 | 3 | 1.61799 / 39.29 |  |
| 21 | 57.8565 | 3.5 | air |  |
| 22 | 112.8286 | 15.9968 | 1.52802 / 64.14 |  |
| 23 | -29.8272 | 0.3 | air |  |
| 24 | 33.6183 | 9.6778 | 1.49752 / 70.23 |  |
| 25 | 76.0179 | 0.2 | air |  |
| 26 | 17.5066 | 12.9515 | 1.80953 / 50 | asphere |
| 27 | 47.0729 | d42 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 26 | -0.3326 | -4.0808E-06 | 2.5421E-08 | -5.4149E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | Table 1-2 |
| f_2 | focal length | position 2 | 40.76 | mm | 0.163 | printed | Table 1-2 |
| f_3 | focal length | position 3 | 77.81 | mm | 0.311 | printed | Table 1-2 |
| bf_1 | back focal length | position 1 | 15.4 | mm | 0.08 | printed | table |
| bf_2 | back focal length | position 2 | 16.9 | mm | 0.08 | printed | table |
| bf_3 | back focal length | position 3 | 17.2 | mm | 0.08 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The part of the table behind the objective is listed here, surfaces 16 to 43. Surface 41 of the
  patent is surface 26 here.
- The arc of the lamp stands 14.2 mm behind the last lens. The exit pupil of the system lies 1.2,
  2.7 and 3.0 mm further (printed in Table 1-2 as D). It is the focus of the parallel light and is
  used as image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
