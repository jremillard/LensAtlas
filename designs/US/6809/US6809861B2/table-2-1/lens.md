# Zoom illuminator for a fluorescence stereo microscope, 5.73 to 39.5 mm

- lens: US6809861B2/table-2-1
- source: US6809861B2
- example: Table 2-1, in text.md
- type: microscope illuminator
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.73 to 39.5
- wavelength_um: 0.48
- reading: AI

## Description

The zoom illumination of a fluorescence stereo microscope by Olympus Corporation, from the patent
"Optical apparatus". It does not go through the objective, but beside it: the lens of table-2-2
brings the light to the sample. The focal length is 5.73 to 39.5 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 480 nm, the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d34 |
|---|---|---|---|---|
| 1 | 5.73 | 34.59 | 84.183 | 15.3972 |
| 2 | 29.94 | 78.559 | 40.214 | 16.79837 |
| 3 | 39.5 | 114.231 | 4.542 | 15.93814 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11 | 1.52236 / 64.14 |  |
| 2 | infinity | 11 | 1.52236 / 64.14 | reflecting surface of a prism in the patent |
| 3 | infinity | 0.7 | air |  |
| 4 | 26.279 | 5 | 1.49267 / 70.23 | element 1 |
| 5 | 50.943 | d5 | air |  |
| 6 | 59.166 | 3.5 | 1.49267 / 70.23 | element 2 |
| 7 | -86.083 | 0.5 | air |  |
| 8 | 74.151 | 6.3 | 1.49267 / 70.23 | element 3 |
| 9 | -19.074 | 3 | 1.60711 / 39.21 | element 4 |
| 10 | -91.845 | d10 | air |  |
| 11 | -13.205 | 4 | 1.52236 / 64.14 | element 5 |
| 12 | -10.234 | 23.3 | air |  |
| 13 | infinity | 18.412 | air | stop |
| 14 | -31.135 | 3.5 | 1.52236 / 64.14 | element 6 |
| 15 | -15.113 | 32.015 | air |  |
| 16 | infinity | 10 | 1.52236 / 64.14 |  |
| 17 | infinity | 10 | 1.52236 / 64.14 | reflecting surface of a prism in the patent |
| 18 | infinity | 15 | air |  |
| 19 | 57.9 | 3 | 1.60711 / 39.21 | element 7 |
| 20 | 34.04 | 46.359 | air |  |
| 21 | -24.498 | 6 | 1.52236 / 64.14 | element 8 |
| 22 | -20.741 | 17.715 | air |  |
| 23 | infinity | 4 | 1.52967 / 69 |  |
| 24 | infinity | 0.6 | air |  |
| 25 | infinity | 4 | 1.52967 / 69 |  |
| 26 | infinity | 8 | air |  |
| 27 | -30.1125 | 3 | 1.61799 / 39.29 | element 9 |
| 28 | 57.8565 | 3.5 | air |  |
| 29 | 112.8286 | 15.9968 | 1.52802 / 64.14 | element 10 |
| 30 | -29.8272 | 0.3 | air |  |
| 31 | 33.6183 | 9.6778 | 1.49752 / 70.23 | element 11 |
| 32 | 76.0179 | 0.2 | air |  |
| 33 | 17.5066 | 12.9515 | 1.80953 / 50 | element 12, asphere |
| 34 | 47.0729 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 33 | -0.3326 | -4.0808e-06 | 2.5421e-08 | -5.4149e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.73 | mm | 0.0229 | printed | lens table of Table 2-1 in text.md |
| f_2 | focal length | position 2 | 29.94 | mm | 0.12 | printed | lens table of Table 2-1 in text.md |
| f_3 | focal length | position 3 | 39.5 | mm | 0.158 | printed | lens table of Table 2-1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the pupil on the side of the sample to the lamp, against the light.
- The pupil lies 14.5 mm in front of surface 1. The lamp stands 14.2 mm behind the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
