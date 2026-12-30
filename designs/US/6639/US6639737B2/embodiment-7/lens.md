# Zoom projection lens with a diffractive surface, 48.29 to 62.39 mm

- lens: US6639737B2/embodiment-7
- source: US6639737B2
- example: Numerical Embodiment 7, in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- f_number: 1.7
- half_field_deg: 27.0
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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d12 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|
| 1 | 2500 | 20.01 | 23.74 | 5.08 | 14.11 | 0.7 |
| 2 | 2500 | 15.48 | 22.24 | 8.63 | 13.95 | 3.34 |
| 3 | 2500 | 5.03 | 16.97 | 20.11 | 12.56 | 8.98 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.54 | 6.2 | 1.83400 / 37.2 |  |
| 2 | 463.721 | 0.3 | air |  |
| 3 | 154.537 | 3.2 | 1.60311 / 60.6 |  |
| 4 | 41.16 | 17.68 | air |  |
| 5 | -85.047 | 2.7 | 1.48749 / 70.2 |  |
| 6 | 156.072 | d6 | air |  |
| 7 | -275.003 | 2.5 | 1.80518 / 25.4 |  |
| 8 | 78.324 | 2.99 | air |  |
| 9 | 195.088 | 7.1 | 1.83400 / 37.2 |  |
| 10 | -104.54 | 0.4 | air |  |
| 11 | 58.34 | 10.9 | 1.74400 / 44.8 |  |
| 12 | -176.303 | d12 | air |  |
| 13 | infinity | 0.4 | air | aperture stop |
| 14 | -160.774 | 5.9 | 1.71300 / 53.9 |  |
| 15 | -33.288 | 1.8 | 1.83400 / 37.2 |  |
| 16 | -72.383 | d16 | air |  |
| 17 | 96.654 | 1.5 | 1.60311 / 60.6 |  |
| 18 | 42.573 | d18 | air |  |
| 19 | -26.491 | 2.2 | 1.69895 / 30.1 |  |
| 20 | 81.583 | 12.4 | 1.48749 / 70.2 |  |
| 21 | -40.959 | 0.29 | air |  |
| 22 | -1136.135 | 8 | 1.74978 / 37.6 |  |
| 23 | -62.837 | d23 | air | diffractive |
| 24 | 122.564 | 9.8 | 1.7200 / 50.2 |  |
| 25 | -124.504 | 10 | air |  |
| 26 | infinity | 45 | 1.51633 / 64.1 |  |
| 27 | infinity | 0 | air |  |
| 28 | infinity | 0.7 | 1.76000 / 55.0 |  |
| 29 | infinity | 0 | air |  |
| 30 | infinity | 0.2 | 1.50000 / 65.0 |  |
| 31 | infinity | 0 | air |  |
| 32 | infinity | 2.3 | 1.49000 / 65.0 |  |
| 33 | infinity | 9.772 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 23 | -0.000160166 | 5.95525E-08 | -6.56029E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.29 | mm | 0.19316 | printed | table header and table of the spaces |
| f_2 | focal length | position 2 | 51.95 | mm | 0.19316 | printed | table header and table of the spaces |
| f_3 | focal length | position 3 | 62.39 | mm | 0.19316 | printed | table header and table of the spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths follow from the table only with the diffractive surface; without it they are
  49.12 to 63.41 mm.
- The distance from the last surface to the panel is not printed. The value here is the image place
  for the screen at 2.5 m; a far screen gives 8.86 mm in all positions.
- The field is that of the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
