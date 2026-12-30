# Zoom projection lens with a diffractive surface, 28.7 to 34.15 mm

- lens: US6639737B2/embodiment-1
- source: US6639737B2
- example: Numerical Embodiment 1, in text.md
- type: zoom projection lens
- elements: 13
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
- Stop: surface 15.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d12 | d15 | d17 | d22 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 2500 | 3.05 | 0.8 | 2.39 | 7.29 | 0.5 | 2.04 | 23.535 |
| 2 | 2500 | 2.05 | 0.78 | 4.12 | 5.09 | 1.97 |  |  |
| 3 | 2500 | 1.14 | 0.8 | 5.96 | 2.8 | 3.33 | 2.34 | 20.105 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.853 | 3.45 | 1.88761 / 40.8 |  |
| 2 | -501.819 | 0.15 | air |  |
| 3 | 36.519 | 1.5 | 1.48898 / 70.2 |  |
| 4 | 16.443 | 3.76 | air |  |
| 5 | 202.078 | 1.5 | 1.48898 / 70.2 |  |
| 6 | 34.134 | 0.96 | air |  |
| 7 | 106.98 | 1.5 | 1.88761 / 40.8 |  |
| 8 | 43.452 | d8 | air |  |
| 9 | 25.776 | 2.61 | 1.79098 / 26.3 |  |
| 10 | -129.321 | 0.93 | air |  |
| 11 | -38.71 | 1.5 | 1.85415 / 23.8 |  |
| 12 | 1219.482 | d12 | air |  |
| 13 | 24.239 | 2.45 | 1.56583 / 60.7 |  |
| 14 | -2587.97 | 0.29 | air |  |
| 15 | infinity | d15 | air | aperture stop |
| 16 | -57.578 | 1.5 | 1.73704 / 51.5 |  |
| 17 | 40.903 | d17 | air |  |
| 18 | -22.239 | 1.5 | 1.76787 / 26.5 |  |
| 19 | 39.088 | 5.3 | 1.60524 / 60.6 |  |
| 20 | -25.129 | 0.15 | air |  |
| 21 | -1207.754 | 4.05 | 1.88761 / 40.8 |  |
| 22 | -34.112 | d22 | air | diffractive |
| 23 | 47.981 | 3.77 | 1.88761 / 40.8 |  |
| 24 | -1446.018 | 5.14 | air |  |
| 25 | infinity | 41.5 | 1.62528 / 58.2 |  |
| 26 | infinity | 2.844 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 22 | -0.00032411 | 2.4154E-07 | 5.9767E-10 |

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
  29.36 to 34.91 mm.
- The distance from the last surface to the panel is not printed. The value here is the image place
  for the screen at 2.5 m; a far screen gives 2.52 mm in all positions.
- F-number and field of the middle position are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
