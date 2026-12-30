# Real-image viewfinder of an autofocus camera, angular magnification 0.45

- lens: US5721979A/finder
- source: US5721979A
- example: Fourth embodiment, finder optical system 41 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus for a lens-shutter camera, from the patent "Camera". The first two lenses,
the objective, also serve the autofocus: a half mirror behind them lets the infrared light of the
range finder out through the same two lenses. A small picture forms in front of the long prism, and
the eyepiece shows it to the eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4 mm for drawings.
- Field: not given.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.6732 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 61.5408 | 1.3 | air | asphere |
| 3 | 11.03 | 4.5 | 1.52542 / 55.78 | element 2 |
| 4 | -6.3137 | 8 | air | asphere |
| 5 | 8.5002 | 2.43 | 1.52542 / 55.78 | element 3, asphere |
| 6 | 71.6141 | 1.68 | air |  |
| 7 | 57 | 27.8 | 1.52542 / 55.78 | prism with two curved faces, element 4 |
| 8 | -34.901 | 0.5 | air |  |
| 9 | 30.2645 | 2.8 | 1.49241 / 57.66 | element 5, asphere |
| 10 | -23.255 | 16.5 | air |  |
| 11 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0043 | 2.3183E-03 | -2.6944E-04 | 3.7488E-06 | 0 |
| 2 | -0.0299 | 3.44E-03 | -2.2672E-04 | 3.7361E-06 | 0 |
| 4 | -0.0366 | 7.4091E-05 | 1.6885E-05 | 3.5014E-07 | 0 |
| 5 | 0.0459 | -6.1588E-04 | 5.1648E-06 | -1.6888E-07 | 0 |
| 9 | -0.0138 | -2.7114E-05 | 1.0728E-06 | -4.4343E-08 | 5.2911E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | on the axis | 0 | 1/m | 1 | printed | text: the picture is viewed by the eye, so the light leaves nearly parallel |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 10 is printed +23.2550. With the minus sign the light leaves nearly parallel
  (-0.6 dioptres), as it must for the eye; with the plus sign it would leave at -25 dioptres.
- The term A8 of surface 2 is printed 8.7361E-06 here and 3.7361E-06 in the table of the autofocus
  optics, which has the same lens. The second makes the picture sharper at the edge of the beam and
  is used.
- The angular magnification 0.45 is calculated from the table; the patent does not print it.
- Surface 11 is the place of the eye, 16.5 mm behind the last lens.
- The prisms are listed as blocks of glass, so the light path is unfolded.
- The table of the autofocus optics is left out: its light source stands 3.1 mm behind the half
  mirror, but the light comes together 7.6 mm behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
