# Zoom projection lens with a diffractive surface, 28.7 to 34.15 mm

- lens: US6639737B2/embodiment-4
- source: US6639737B2
- example: Numerical Embodiment 4, in text.md
- type: zoom projection lens
- elements: 11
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
- Stop: surface 11.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d8 | d11 | d13 | d18 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 2500 | 7.7 | 1.18 | 3.14 | 8.58 | 0.5 | 2.04 | 23.535 |
| 2 | 2500 | 7.34 | 0.89 | 5.69 | 6.04 | 1.13 |  |  |
| 3 | 2500 | 7.02 | 0.5 | 8.2 | 3.55 | 1.83 | 2.34 | 20.105 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 191.878 | 2.66 | 1.80768 / 46.6 |  |
| 2 | -115.943 | 0.15 | air |  |
| 3 | 84.429 | 2.09 | 1.76099 / 27.5 |  |
| 4 | 356.453 | 0.15 | air |  |
| 5 | 44.503 | 1.5 | 1.48898 / 70.2 |  |
| 6 | 14.456 | d6 | air |  |
| 7 | -21.815 | 1.5 | 1.58447 / 40.8 |  |
| 8 | -68.834 | d8 | air |  |
| 9 | 24.741 | 2.65 | 1.77582 / 49.6 |  |
| 10 | -233.839 | 0.3 | air |  |
| 11 | infinity | d11 | air | aperture stop |
| 12 | -31.363 | 1.5 | 1.48898 / 70.2 |  |
| 13 | 33.754 | d13 | air |  |
| 14 | -81.904 | 1.5 | 1.85415 / 23.8 |  |
| 15 | 34.179 | 4.79 | 1.62261 / 60.3 |  |
| 16 | -46.723 | 0.15 | air |  |
| 17 | 859.297 | 3.5 | 1.83897 / 42.7 |  |
| 18 | -45.988 | d18 | air | diffractive |
| 19 | 72.837 | 4.38 | 1.83897 / 42.7 |  |
| 20 | -72.53 | 5.14 | air |  |
| 21 | infinity | 41.5 | 1.62528 / 58.2 |  |
| 22 | infinity | 2.812 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 18 | -0.0003617 | 4.9433E-07 | 2.8384E-10 |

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
  29.41 to 34.97 mm.
- The distance from the last surface to the panel is not printed. The value here is the image place
  for the screen at 2.5 m; a far screen gives 2.48 mm in all positions.
- The text prints one thickness of this table as d without its number; it stands in the right place.
- F-number and field of the middle position are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
