# Zoom viewfinder of three plastic lenses, 0.35x to 0.75x

- lens: US5155517A/example-1
- source: US5155517A
- example: First embodiment, Tables 1 to 3, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 12
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder for a compact camera, by Kodak. Two lenses form a real image that can be zoomed, and a
third one shows it to the eye. Four mirrors turn it upright. The image moves a little during the
zoom, so the frame that limits the view is a thick block.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Acrylic is taken as 1.49176 / 57.4; the patent prints no index.

## System

- Object at infinity.
- Stop: 22.39 behind surface 6, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- No image: the light goes to the eye. The last thickness is the distance to the eye.

| position | d2 | d4 |
|---|---|---|
| 1 | 16.5 | 32.826 |
| 2 | 14.851 | 33.591 |
| 3 | 13.476 | 34.373 |
| 4 | 12.333 | 35.157 |
| 5 | 11.929 | 35.47 |
| 6 | 11.372 | 35.938 |
| 7 | 10.548 | 36.722 |
| 8 | 9.84 | 37.501 |
| 9 | 9.218 | 38.285 |
| 10 | 8.672 | 39.067 |
| 11 | 8.187 | 39.849 |
| 12 | 7.767 | 40.824 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -85.988 | 1 | 1.49176/57.4 |  |
| 2 | 4.933 | d2 | air | asphere |
| 3 | 13.759 | 2.5 | 1.49176/57.4 |  |
| 4 | -7.959 | d4 | air | asphere |
| 5 | 25.24 | 3 | 1.49176/57.4 | asphere |
| 6 | -12.443 | 22.39 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.3882E-03 | 1.5508E-05 | -9.333E-06 | 4.2796E-07 | 6.9955E-08 | 5.6732E-09 |
| 4 | 0 | 8.6265E-04 | -1.3786E-04 | 2.175E-05 | -1.0064E-06 | -5.6207E-08 | 4.3911E-09 |
| 5 | 0 | -7.1589E-05 | -3.226E-06 | 1.5573E-08 | 1.5367E-09 | 5.6142E-12 | -8.8297E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | angular magnification | position 1 | 0.351 |  | 0.002 | printed | Table 3, text.md |
| m_2 | angular magnification | position 2 | 0.39 |  | 0.002 | printed | Table 3, text.md |
| m_3 | angular magnification | position 3 | 0.43 |  | 0.002 | printed | Table 3, text.md |
| m_4 | angular magnification | position 4 | 0.47 |  | 0.002 | printed | Table 3, text.md |
| m_5 | angular magnification | position 5 | 0.486 |  | 0.002 | printed | Table 3, text.md |
| m_6 | angular magnification | position 6 | 0.51 |  | 0.002 | printed | Table 3, text.md |
| m_7 | angular magnification | position 7 | 0.55 |  | 0.002 | printed | Table 3, text.md |
| m_8 | angular magnification | position 8 | 0.59 |  | 0.002 | printed | Table 3, text.md |
| m_9 | angular magnification | position 9 | 0.63 |  | 0.002 | printed | Table 3, text.md |
| m_10 | angular magnification | position 10 | 0.67 |  | 0.002 | printed | Table 3, text.md |
| m_11 | angular magnification | position 11 | 0.71 |  | 0.002 | printed | Table 3, text.md |
| m_12 | angular magnification | position 12 | 0.752 |  | 0.002 | printed | Table 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The mirrors are left out. Their light path is not in the table: Z2 is only the part that changes.
  30.2 mm was added to Z2 in all positions. With this number all twelve printed magnifications
  follow to 0.0006, and the light reaches the eye with about -0.5 diopters.
- Z2 of the last position (10.624) seems to be 0.2 mm too large: the image jumps there by 0.7
  diopters. It is given as printed.
- Misprint: Z2 at the magnification .390 is printed 2.391. With 3.391 the series is even and the
  image stays in place.
- The mirrors turn the image upright. Without them it is upside down here.
- The table was read by an AI from the text of the patent and traced before it was taken.
