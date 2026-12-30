# Zoom projection lens with a diffractive surface, 28.7 to 34.15 mm

- lens: US6639737B2/embodiment-2
- source: US6639737B2
- example: Numerical Embodiment 2, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for projectors, with a diffractive surface on one lens near the panel to correct the
color. The table runs from the screen to the panel. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design wavelength of
  587.6 nm, first order, so in radians 2π φ / 0.0005876. At another wavelength λ the path is φ λ / 587.6. A negative C2
  focuses. The patent numbers the terms C1 to C3. Here the number is the power of r.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d10 | d13 | d15 | d20 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 2500 | 3.91 | 1.31 | 4.66 | 6.85 | 0.5 | 2.04 | 23.535 |
| 2 | 2500 | 3.1 | 0.8 | 6.4 | 5.09 | 1.85 |  |  |
| 3 | 2500 | 1.98 | 0.8 | 8.2 | 3.15 | 3.1 | 2.34 | 20.105 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.312 | 3.25 | 1.88761 / 40.8 |  |
| 2 | -196.96 | 0.15 | air |  |
| 3 | 57.516 | 1.5 | 1.48898 / 70.2 |  |
| 4 | 17.788 | 3.68 | air |  |
| 5 | -205.806 | 1.5 | 1.48898 / 70.2 |  |
| 6 | 35.915 | d6 | air |  |
| 7 | 71.461 | 2.14 | 1.85415 / 23.8 |  |
| 8 | -71.628 | 0.97 | air |  |
| 9 | -30.249 | 1.5 | 1.85415 / 23.8 |  |
| 10 | -185.579 | d10 | air |  |
| 11 | 23.76 | 2.68 | 1.69369 / 54.8 |  |
| 12 | -417.683 | 0.3 | air |  |
| 13 | infinity | d13 | air | aperture stop |
| 14 | -37.918 | 1.5 | 1.71582 / 53.9 |  |
| 15 | 48.56 | d15 | air |  |
| 16 | -41.883 | 1.5 | 1.79116 / 25.7 |  |
| 17 | 32.945 | 5.27 | 1.65347 / 56.2 |  |
| 18 | -35.76 | 0.15 | air |  |
| 19 | 643.247 | 3.82 | 1.88761 / 40.8 |  |
| 20 | -41.473 | d20 | air | diffractive |
| 21 | 60.123 | 3.76 | 1.88761 / 40.8 |  |
| 22 | -204.386 | 5.14 | air |  |
| 23 | infinity | 41.5 | 1.62528 / 58.2 |  |
| 24 | infinity | 2.822 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 20 | -0.00036216 | 4.3461E-07 | 6.7412E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.1148 | printed | table header and table of the spaces |
| f_2 | focal length | position 2 | 31.3 | mm | 0.1148 | printed | table header and table of the spaces |
| f_3 | focal length | position 3 | 34.15 | mm | 0.1148 | printed | table header and table of the spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths follow from the table only with the diffractive surface; without it they are
  29.44 to 35.00 mm.
- The distance from the last surface to the panel is not printed. The value here is the image place
  for the screen at 2.5 m; a far screen gives 2.49 mm in all positions.
- F-number and field of the middle position are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
