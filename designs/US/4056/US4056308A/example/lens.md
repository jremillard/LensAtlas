# Copier zoom lens with a mirror, 3 elements used twice, 1:1 to 1:0.615

- lens: US4056308A/example
- source: US4056308A
- example: Example
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a copier that makes the copy smaller. The light goes through three lenses to a mirror and
comes back through the same three lenses, so it works like a symmetric lens of six. Two of the three
move to change the magnification, while the distance from paper to drum stays the same. It is given
unfolded here, with the mirror as a flat stop. From the patent "Variable focal length reflector lens
system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/8 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | magnification | d2 | d6 | d7 | d11 | image distance | object distance |
|---|---|---|---|---|---|---|---|
| 1 | -1.007 | 1.3213 | 10.6175 | 10.6175 | 1.3213 | 638.988 | 634.145 |
| 2 | -0.8 | 1.7455 | 10.1933 | 10.1933 | 1.7455 | 560.386 | 712.747 |
| 3 | -0.615 | 3.4044 | 8.5341 | 8.5341 | 3.4044 | 472.748 | 800.384 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.5909 | 18.3327 | 1.58913 / 61.27 |  |
| 2 | 803.8407 | d2 | air |  |
| 3 | 944.259 | 7.4816 | 1.59197 / 48.51 |  |
| 4 | 50.6684 | 9.5552 | air |  |
| 5 | 90.9673 | 7.8389 | 1.60311 / 60.6 |  |
| 6 | 156.2357 | d6 | air |  |
| 7 | infinity | d7 | air | stop, the mirror |
| 8 | -156.2357 | 7.8389 | 1.60311 / 60.6 |  |
| 9 | -90.9673 | 9.5552 | air |  |
| 10 | -50.6684 | 7.4816 | 1.59197 / 48.51 |  |
| 11 | -944.259 | d11 | air |  |
| 12 | -803.8407 | 18.3327 | 1.58913 / 61.27 |  |
| 13 | -63.5909 | image distance | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1 | -1.007 |  | 0.0035 | printed | table, brackets in front of S1 |
| m_2 | magnification | position 2 | -0.8 |  | 0.0035 | printed | table, brackets in front of S1 |
| m_3 | magnification | position 3 | -0.615 |  | 0.005 | printed | table, brackets in front of S1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Converted from inches.
- The image distances in the table are calculated, see below.
- The patent prints one half of the lens, surfaces 1 to 6 and the mirror. The other half is its
  mirror image, because the light passes the same lenses again.
- The distances to the object and the image are not printed. The first one is chosen so that the
  magnification of position 1 is the printed 1.007. The others follow from the rule that the
  distance between object and image stays the same, 1273.1 mm without the lens. They give the
  printed magnifications 0.8 and 0.615, so these two are real tests.
- The table was read by an AI from the text of the patent and traced before it was taken.
