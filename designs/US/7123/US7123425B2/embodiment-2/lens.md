# Zoom lens with a folding prism, 4.1 to 11.9 mm

- lens: US7123425B2/embodiment-2
- source: US7123425B2
- example: Embodiment 2, numerical data 2 in text.md
- type: zoom lens
- elements: 13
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

| position | focal length | F-number | half field (deg) | d5 | d9 | d10 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 2.86 | 39.365 | 1 | 7.75 | 7.26 | 1.11 | 1.67 |
| 2 | 6.98 | 3.51 | 22.605 | 4.31 | 4.44 | 4.27 | 4.77 | 1 |
| 3 | 11.9 | 4.38 | 13.12 | 7.75 | 1 | 1 | 7.67 | 1.37 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.02 | 4.25 | 1.8467 / 23.8 | asphere |
| 2 | infinity | 4.1 | 1.8467 / 23.8 | mirror inside the prism, drawn straight |
| 3 | infinity | 0.1 | air |  |
| 4 | 23.56 | 1.96 | 1.7495 / 35.3 | asphere |
| 5 | -13.68 | d5 | air |  |
| 6 | -7.8 | 0.7 | 1.7440 / 44.8 | asphere |
| 7 | 9.64 | 1.1 | air | asphere |
| 8 | 20.91 | 1.13 | 1.7552 / 27.5 |  |
| 9 | -18.83 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 7.84 | 1.73 | 1.4875 / 70.2 | asphere |
| 12 | -63.54 | 1.08 | air |  |
| 13 | 18.33 | 1.8 | 1.4875 / 70.2 |  |
| 14 | -12.12 | 0.1 | air |  |
| 15 | 15.54 | 1.93 | 1.6204 / 60.3 | asphere |
| 16 | -11.42 | 2.71 | 1.6989 / 30.1 |  |
| 17 | 4.02 | d17 | air |  |
| 18 | 7.22 | 1.62 | 1.4875 / 70.2 |  |
| 19 | -20.57 | d19 | air |  |
| 20 | infinity | 0 | 1.6779 / 31.6 |  |
| 21 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 22 | infinity | 0.6 | air |  |
| 23 | infinity | 0.5 | 1.5163 / 64.1 |  |
| 24 | infinity | 1.04 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.1608E-04 | -6.1735E-07 | -4.5767E-09 |
| 4 | 0 | -2.0079E-04 | -9.311E-08 | 1.0294E-08 |
| 6 | 0 | 5.7738E-04 | 6.1928E-06 | 3.8289E-07 |
| 7 | 0 | -1.2116E-04 | 2.4022E-07 | 1.1537E-06 |
| 11 | 0 | -5.9238E-04 | -4.7973E-06 | -2.0809E-07 |
| 15 | 0 | -1.5057E-04 | 2.595E-06 | 4.1292E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.02 | printed | zoom data |
| f_2 | focal length | position 2 | 6.98 | mm | 0.02 | printed | zoom data |
| f_3 | focal length | position 3 | 11.9 | mm | 0.02 | printed | zoom data |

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
