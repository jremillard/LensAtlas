# Zoom viewfinder of three plastic lenses, range 2.8

- lens: US5155517A/example-2
- source: US5155517A
- example: Second embodiment, Tables 4 to 6, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder for a compact camera, by Kodak. Only the middle one of its three lenses moves for the
zoom; two of the four mirrors move with it and keep the image in focus for the eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Acrylic is taken as 1.49176 / 57.4; the patent prints no index.

## System

- Object at infinity.
- Stop: 22.24 behind surface 6, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- No image: the light goes to the eye. The last thickness is the distance to the eye.

| position | d2 | d4 |
|---|---|---|
| 1 | 24.0833 | 35.5 |
| 2 | 12.1651 | 39.1547 |
| 3 | 4.6981 | 45.367 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.1866 | 1 | 1.49176/57.4 |  |
| 2 | 14.2806 | d2 | air | asphere |
| 3 | 11.6342 | 2.7 | 1.49176/57.4 |  |
| 4 | -13.261 | d4 | air | asphere |
| 5 | 92.0099 | 3.1 | 1.49176/57.4 |  |
| 6 | -10.7746 | 22.24 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.581581 | -6.6976E-04 | 3.0536E-05 | -2.0633E-06 | 3.1544E-08 | 2.6902E-09 | -7.8763E-11 |
| 4 | -6.59321 | 6.9506E-05 | -2.2428E-05 | 2.67E-06 | -6.5908E-08 | -2.5406E-09 | 9.6469E-11 |
| 6 | -1.28134 | -7.7865E-06 | 1.4656E-06 | -6.9094E-08 | -1.2694E-10 | 3.3673E-11 | -2.9428E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| range | magnification in position 3 over that in position 1 | positions 1 and 3 | 2.8 |  | 0.05 | printed | text.md: a 2.8x real image zoom viewfinder |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces Z2 contain the whole light path over the mirrors. The mirrors are left out here;
  without them the image is upside down.
- Calculated: angular magnification 0.395, 0.651, 1.097; the light reaches the eye with -0.38,
  -0.43, -0.93 diopters.
- The exponents of the conic constants stand in a line of their own in the text. They are read as
  -5.81581E-01, -6.59321E+00 and -1.28134E+00, for the surfaces 2, 4 and 6.
- The table was read by an AI from the text of the patent and traced before it was taken.
