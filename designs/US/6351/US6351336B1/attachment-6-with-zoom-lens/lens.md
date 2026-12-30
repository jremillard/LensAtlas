# Close-up attachment of three lenses on a zoom lens, object at 626.92 mm

- lens: US6351336B1/attachment-6-with-zoom-lens
- source: US6351336B1
- example: Embodiment 6 (Table 8) and Table 1 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 10.086 to 786.63
- magnification: -0.01457 to -0.2404
- wavelength_um: 0.5876
- reading: AI

## Description

A close-up attachment by Fuji Photo Optical on the front of a television zoom lens. The attachment
(surfaces 1 to 5, a cemented pair and a single lens, focal length 805 mm) lets the zoom lens focus
at 626.92 mm. The zoom lens behind it (surfaces 6 to 44) is that of the file embodiment-1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 24.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the paraxial image of the object behind the prism; the patent does not print the last
  distance.

| position | focal length | object distance | d12 | d20 | d23 | d44 |
|---|---|---|---|---|---|---|
| 1 | 10.086 | 626.92 | 2.74 | 52.29 | 2.45 | 10.37981 |
| 2 | 52.945 | 626.92 | 36.83 | 14.16 | 6.49 | 10.37009 |
| 3 | 786.63 | 626.92 | 52.18 | 3.72 | 1.58 | 10.3525 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 563.041 | 6.1 | 1.5168 / 64.2 | element 1 |
| 2 | -5090.23 | 2.5 | 1.75519 / 27.5 | element 2 |
| 3 | 688.201 | 3.6 | air |  |
| 4 | 570.598 | 4.84 | 1.51742 / 52.1 | element 3 |
| 5 | -917.626 | 3.99 | air |  |
| 6 | -1500 | 2.35 | 1.80517 / 25.4 | element 4 |
| 7 | 83 | 12.71 | 1.48749 / 70.2 | element 5 |
| 8 | -180.55 | 5.23 | air |  |
| 9 | 100.1 | 7.22 | 1.61772 / 49.8 | element 6 |
| 10 | -1650 | 0.12 | air |  |
| 11 | 59.44 | 6.35 | 1.74319 / 49.3 | element 7 |
| 12 | 170.8 | d12 | air |  |
| 13 | 101.3 | 0.82 | 1.8348 / 42.7 | element 8 |
| 14 | 14.21 | 4.71 | air |  |
| 15 | -114.5 | 0.82 | 1.80609 / 40.9 | element 9 |
| 16 | 29.08 | 2.99 | air |  |
| 17 | 22.9 | 4.87 | 1.84665 / 23.9 | element 10 |
| 18 | -36.14 | 0.29 | air |  |
| 19 | -29.7 | 0.82 | 1.834 / 37.1 | element 11 |
| 20 | 46.5 | d20 | air |  |
| 21 | -24.93 | 0.82 | 1.79951 / 42.2 | element 12 |
| 22 | 27.5 | 3.42 | 1.84665 / 23.9 | element 13 |
| 23 | -1230 | d23 | air |  |
| 24 | infinity | 3.2 | air | stop |
| 25 | -141 | 4.31 | 1.51454 / 54.6 | element 14 |
| 26 | -29.3 | 0.12 | air |  |
| 27 | 74.1 | 4.63 | 1.51454 / 54.6 | element 15 |
| 28 | -74.1 | 0.19 | air |  |
| 29 | 46 | 7.62 | 1.48749 / 70.2 | element 16 |
| 30 | -34.56 | 2 | 1.80609 / 40.9 | element 17 |
| 31 | 505 | 9.43 | air |  |
| 32 | 335.5 | 4.55 | 1.5168 / 64.2 | element 18 |
| 33 | -47 | 11.74 | air |  |
| 34 | 30.4 | 6.45 | 1.53172 / 48.9 | element 19 |
| 35 | -30.4 | 1.3 | 1.834 / 37.1 | element 20 |
| 36 | 23.8 | 2.38 | air |  |
| 37 | 56.77 | 6.37 | 1.48749 / 70.2 | element 21 |
| 38 | -18.5 | 1.3 | 1.79951 / 42.2 | element 22 |
| 39 | -66.05 | 0.2 | air |  |
| 40 | 68.9 | 5.43 | 1.51824 / 58.9 | element 23 |
| 41 | -25.1 | 0 | air |  |
| 42 | infinity | 33 | 1.58266 / 46.4 | prism |
| 43 | infinity | 13.2 | 1.51633 / 64 | filter |
| 44 | infinity | d44 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1, object at the given distance | -0.01457 |  | 4.371e-05 | printed | Table 8 in text.md |
| m_2 | magnification | position 2, object at the given distance | -0.05829 |  | 0.00017487 | printed | Table 8 in text.md |
| m_3 | magnification | position 3, object at the given distance | -0.2404 |  | 0.0007212 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom lens is focused at 3 m, as the text says: its second lens part moves 1.78 mm toward the
  object, so space 8 is 5.23 instead of 7.01, and space 12 is 1.78 longer than printed in Table 1.
  All three magnifications then follow, and the image stays in its place behind the prism.
- The zoom lens alone has f/1.99 to f/2.6 for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
