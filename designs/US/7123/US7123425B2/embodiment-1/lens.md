# Zoom lens with a folding prism, 4.1 to 11.72 mm

- lens: US7123425B2/embodiment-1
- source: US7123425B2
- example: Embodiment 1, numerical data 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a flat digital camera, by Olympus. A glass prism behind (or with) the first lens
turns the light by 90 degrees, so that the long part of the lens lies inside the camera. The groups
behind it move to zoom. Drawn straight here.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 2.86 | 39.365 | 1 | 8.29 | 6.86 | 2.87 | 1 |
| 2 | 6.94 | 3.51 | 22.605 | 5.96 | 3.33 | 4.7 | 4.68 | 1.36 |
| 3 | 11.72 | 4.38 | 13.12 | 8.29 | 1 | 1 | 8.74 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.8 | 4.18 | 1.8467 / 23.8 | asphere |
| 2 | infinity | 3.88 | 1.8467 / 23.8 | mirror inside the prism, drawn straight |
| 3 | infinity | 0.1 | air |  |
| 4 | 14.51 | 1.94 | 1.7495 / 35.3 | asphere |
| 5 | -20.65 | d5 | air |  |
| 6 | -7.52 | 0.7 | 1.7000 / 48.1 | asphere |
| 7 | 6.7 | 0.79 | air | asphere |
| 8 | 15.48 | 1.44 | 1.7552 / 27.5 |  |
| 9 | -23.46 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 30.4 | 1.13 | 1.4875 / 70.2 |  |
| 12 | -46.25 | d12 | air |  |
| 13 | 6.31 | 3.07 | 1.4875 / 70.2 | asphere |
| 14 | -11.54 | 0.1 | air |  |
| 15 | 8.32 | 1.95 | 1.5163 / 64.1 | asphere |
| 16 | -21.14 | 1.89 | 1.7282 / 28.5 |  |
| 17 | 4 | d17 | air |  |
| 18 | 12.33 | 1.53 | 1.6031 / 60.6 |  |
| 19 | -14.86 | d19 | air |  |
| 20 | infinity | 0 | air |  |
| 21 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 22 | infinity | 0.6 | air |  |
| 23 | infinity | 0.5 | 1.5163 / 64.1 |  |
| 24 | infinity | 1.04 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.4025E-04 | 2.264E-07 | -1.0953E-08 |
| 4 | 0 | -2.1901E-04 | 9.7085E-08 | 7.4441E-09 |
| 6 | 0 | 5.234E-04 | 1.4142E-05 | -2.1045E-08 |
| 7 | 0 | -7.7041E-04 | 1.0353E-05 | 2.8905E-07 |
| 13 | 0 | -5.9344E-04 | -1.6321E-05 | -3.5256E-07 |
| 15 | 0 | -2.981E-04 | 3.4617E-06 | 1.3142E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.02 | printed | zoom data |
| f_2 | focal length | position 2 | 6.94 | mm | 0.02 | printed | zoom data |
| f_3 | focal length | position 3 | 11.72 | mm | 0.02 | printed | zoom data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism turns the light by 90 degrees. The mirror is one of the plane surfaces inside the glass.
  The lens is drawn straight, so this surface does nothing, and the negative distances that the
  patent prints because of the turned axes are positive here. For the same reason the surfaces in
  front of the mirror have the other sign than in the patent. The text calls the first element
  concave on both sides or concave to the front, which fits.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
