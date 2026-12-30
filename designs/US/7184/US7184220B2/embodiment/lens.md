# Zoom lens for a one-chip projector, 28 to 34 mm

- lens: US7184220B2/embodiment
- source: US7184220B2
- example: Lens data of the embodiment in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Small zoom lens of seven lenses for a projector with one micromirror chip. Both groups move. By
Nittoh Kogaku K.K., from the patent "Projection zoom lens and projector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2400 from surface 1.
- Stop: 2.765 behind surface 10, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use an entrance pupil of 9.5 mm
  for drawings.
- Field: not given in the text.
- Image plane: calculated, the paraxial focus.

| position | focal length | d6 | d16 |
|---|---|---|---|
| 1 | 28.328 | 12.29 | 0.548 |
| 2 | 31.79 | 6.36 | 2.608 |
| 3 | 34.056 | 3.07 | 3.987 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.018 | 1.6 | 1.72825 / 28.46 | element 1 |
| 2 | 18.452 | 5.89 | air |  |
| 3 | -69.203 | 1.5 | 1.48749 / 70.24 | element 2 |
| 4 | 25.395 | 1.49 | air |  |
| 5 | 26.677 | 4.55 | 1.834 / 37.16 | element 3 |
| 6 | 185.001 | d6 | air |  |
| 7 | 25.331 | 3.92 | 1.6968 / 55.53 | element 4 |
| 8 | 406.287 | 3 | air |  |
| 9 | 30.023 | 2.92 | 1.7432 / 49.34 | element 5 |
| 10 | 119.757 | 5.53 | air |  |
| 11 | -27.655 | 1 | 1.80518 / 25.42 | element 6, asphere |
| 12 | 26.573 | 1.93 | air | asphere |
| 13 | 126.608 | 3.73 | 1.7432 / 49.34 | element 7 |
| 14 | -17.87 | 28.52 | air |  |
| 15 | infinity | 3 | 1.48749 / 70.24 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -8.6622E-05 | 1.9452E-06 | -4.576E-08 | 4.814E-10 |
| 12 | 0 | -4.9112E-05 | 1.7564E-06 | -4.1212E-08 | 4.0805E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.328 | mm | 0.05 | printed | Lens data of the embodiment in text.md |
| f_3 | focal length | position 3 | 34.056 | mm | 0.05 | printed | Lens data of the embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the stop "on the screen side" of the lens with surfaces 11 and 12; it does not
  print where in the space.
- Printed focal lengths of the groups are -51.915 and 29.912; the table gives -52.05 and 29.93. All
  printed focal lengths are about 0.1 percent shorter than those at the d line. The plots of the
  patent use 550 nm, so the focal lengths probably belong to that color.
- The image is calculated for a screen 2400 mm in front of the lens, the distance named in the
  patent. The printed space of 0.48 mm behind the cover glass suits another focus setting. The
  printed back focus of 38.783 could not be followed.
- On the axis the zones of the aperture focus within 0.1 mm of each other up to about f/2.8 at the
  wide end. The patent speaks of 0.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
