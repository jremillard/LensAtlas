# Zoom lens with a folding prism, 3.33 to 12.4 mm

- lens: US7123425B2/embodiment-4
- source: US7123425B2
- example: Embodiment 4, numerical data 4 in text.md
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d10 | d11 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 2.8 | 35.95 | 1 | 7.79 | 5.7 | 1.18 |
| 2 | 7.13 | 3.57 | 21.15 | 4.79 | 4 | 3.64 | 3.24 |
| 3 | 12.4 | 4.82 | 12.15 | 7.79 | 1 | 1 | 5.88 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -525.35 | 0.7 | 1.8467 / 23.8 | asphere |
| 2 | 8.83 | 1.08 | air | asphere |
| 3 | infinity | 4.6 | 1.8467 / 23.8 |  |
| 4 | infinity | 4.6 | 1.8467 / 23.8 | mirror inside the prism, drawn straight |
| 5 | infinity | 0.1 | air |  |
| 6 | 34.74 | 2.06 | 1.7620 / 40.1 | asphere |
| 7 | -10.58 | d7 | air |  |
| 8 | -10.04 | 0.7 | 1.6204 / 60.3 | asphere |
| 9 | 8.5 | 1.26 | 1.7552 / 27.5 |  |
| 10 | 17.3 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 4.99 | 3.26 | 1.4875 / 70.2 | asphere |
| 13 | -12.81 | 0.24 | air |  |
| 14 | 7.51 | 3.52 | 1.4875 / 70.2 | asphere |
| 15 | -4.94 | 0.7 | 1.7552 / 27.5 |  |
| 16 | 3.94 | d16 | air |  |
| 17 | 6.93 | 1.42 | 1.6668 / 33.1 |  |
| 18 | -52.65 | 1.16 | air |  |
| 19 | infinity | 0.16 | air |  |
| 20 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 21 | infinity | 0.6 | air |  |
| 22 | infinity | 0.5 | 1.5163 / 64.1 |  |
| 23 | infinity | 1.04 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.8917E-04 | 5.5062E-06 | -3.3711E-08 |
| 2 | 0 | -1.7221E-04 | 4.1469E-06 | 1.7618E-07 |
| 6 | 0 | -6.2004E-05 | -6.2178E-07 | 1.6587E-08 |
| 8 | 0 | 2.2669E-04 | -2.6936E-07 | -7.9278E-09 |
| 12 | 0 | -7.6279E-04 | -1.4496E-05 | -1.1231E-06 |
| 14 | 0 | -5.6762E-04 | -1.9175E-05 | 4.6853E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 7.13 | mm | 0.02 | printed | zoom data |
| f_3 | focal length | position 3 | 12.4 | mm | 0.02 | printed | zoom data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism turns the light by 90 degrees. The mirror is one of the plane surfaces inside the glass.
  The lens is drawn straight, so this surface does nothing, and the negative distances that the
  patent prints because of the turned axes are positive here. For the same reason the surfaces in
  front of the mirror have the other sign than in the patent. The text calls the first element
  concave on both sides or concave to the front, which fits.
- Focal length of position 1: the patent prints 3.33. The table gives 4.10, like the other
  embodiments, and the printed numbers of the other two positions agree with it, so 3.33 is a
  misprint.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
