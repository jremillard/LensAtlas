# Zoom projection lens with a diffractive surface, 48.33 to 62.23 mm

- lens: US6639737B2/embodiment-5
- source: US6639737B2
- example: Numerical Embodiment 5, in text.md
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

| position | object distance | d6 | d12 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|
| 1 | 2500 | 20.35 | 23.73 | 4.43 | 14.67 | 0.7 |
| 2 | 2500 | 18.54 | 23.47 | 5.41 | 14.47 | 1.98 |
| 3 | 2500 | 4.56 | 20 | 15.86 | 13.97 | 9.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.821 | 5.4 | 1.83400 / 37.2 |  |
| 2 | 3846.35 | 0.3 | air |  |
| 3 | 165.391 | 3.2 | 1.48749 / 70.2 |  |
| 4 | 40.744 | 17.13 | air |  |
| 5 | -94.538 | 2.7 | 1.48749 / 70.2 |  |
| 6 | 228.091 | d6 | air |  |
| 7 | -249.063 | 2.5 | 1.80518 / 25.4 |  |
| 8 | 101.539 | 3.38 | air |  |
| 9 | 2492.387 | 6.7 | 1.83400 / 37.2 |  |
| 10 | -81.49 | 0.37 | air |  |
| 11 | 51.989 | 9.8 | 1.74400 / 44.8 |  |
| 12 | -605.975 | d12 | air |  |
| 13 | -188.772 | 6.7 | 1.71300 / 53.9 | aperture stop |
| 14 | -29.447 | 1.8 | 1.83400 / 37.2 |  |
| 15 | -69.032 | d15 | air |  |
| 16 | 83.164 | 1.5 | 1.50300 / 54.3 |  |
| 17 | 38.084 | d17 | air |  |
| 18 | -26.313 | 2.2 | 1.69895 / 30.1 |  |
| 19 | 98.652 | 14.1 | 1.48749 / 70.2 |  |
| 20 | -38.57 | 0.29 | air |  |
| 21 | -1080.442 | 7.3 | 1.74400 / 44.8 |  |
| 22 | -76.042 | d22 | air |  |
| 23 | 143.88 | 9.5 | 1.80400 / 46.6 | diffractive |
| 24 | -121.332 | 10 | air |  |
| 25 | infinity | 45 | 1.51633 / 64.1 |  |
| 26 | infinity | 0 | air |  |
| 27 | infinity | 0.7 | 1.76000 / 55.0 |  |
| 28 | infinity | 0 | air |  |
| 29 | infinity | 0.2 | 1.50000 / 65.0 |  |
| 30 | infinity | 0 | air |  |
| 31 | infinity | 2.3 | 1.49000 / 65.0 |  |
| 32 | infinity | 9.327 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 |
|---|---|---|
| 23 | -7.76419E-05 | 2.54643E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.33 | mm | 0.19332 | printed | table header and table of the spaces |
| f_2 | focal length | position 2 | 49.63 | mm | 0.19332 | printed | table header and table of the spaces |
| f_3 | focal length | position 3 | 62.23 | mm | 0.19332 | printed | table header and table of the spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths follow from the table only with the diffractive surface; without it they are
  48.73 to 62.73 mm.
- The distance from the last surface to the panel is not printed. The value here is the image place
  for the screen at 2.5 m; a far screen gives 8.41 mm in all positions.
- The text prints one thickness of this table as d without its number; it stands in the right place.
- The field is that of the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
