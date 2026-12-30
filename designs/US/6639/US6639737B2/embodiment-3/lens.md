# Zoom projection lens with a diffractive surface, 28.7 to 34.15 mm

- lens: US6639737B2/embodiment-3
- source: US6639737B2
- example: Numerical Embodiment 3, in text.md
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
| 1 | 2500 | 3.99 | 0.53 | 4 | 7.5 | 0.5 | 2.04 | 23.535 |
| 2 | 2500 | 3.21 | 0.5 | 6.1 | 5.44 | 1.27 |  |  |
| 3 | 2500 | 2.25 | 0.5 | 7.99 | 3.35 | 2.43 | 2.34 | 20.105 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.866 | 3.15 | 1.83876 / 37.2 |  |
| 2 | -176.072 | 0.15 | air |  |
| 3 | 41.739 | 1.5 | 1.48898 / 70.2 |  |
| 4 | 16.154 | 2.8 | air |  |
| 5 | 236.204 | 1.5 | 1.48898 / 70.2 |  |
| 6 | 36.066 | d6 | air |  |
| 7 | 308.317 | 1.93 | 1.85415 / 23.8 |  |
| 8 | -51.886 | 0.57 | air |  |
| 9 | -27.425 | 1.5 | 1.85415 / 23.8 |  |
| 10 | -141.858 | d10 | air |  |
| 11 | 22.02 | 2.63 | 1.72019 / 47.9 |  |
| 12 | 899.965 | 0.33 | air |  |
| 13 | infinity | d13 | air | aperture stop |
| 14 | -30.826 | 1.5 | 1.62261 / 60.3 |  |
| 15 | 41.8 | d15 | air |  |
| 16 | -58.854 | 1.5 | 1.85415 / 23.8 |  |
| 17 | 36.437 | 4.88 | 1.68052 / 55.3 |  |
| 18 | -39.63 | 0.15 | air |  |
| 19 | -2566.075 | 3.44 | 1.88761 / 40.8 |  |
| 20 | -42.942 | d20 | air | diffractive |
| 21 | 72.554 | 3.85 | 1.88761 / 40.8 |  |
| 22 | -94.165 | 5.14 | air |  |
| 23 | infinity | 41.5 | 1.62528 / 58.2 |  |
| 24 | infinity | 2.824 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 20 | -0.00037615 | 3.7625E-07 | 1.0313E-09 |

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
  29.45 to 35.01 mm.
- The distance from the last surface to the panel is not printed. The value here is the image place
  for the screen at 2.5 m; a far screen gives 2.50 mm in all positions.
- F-number and field of the middle position are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
