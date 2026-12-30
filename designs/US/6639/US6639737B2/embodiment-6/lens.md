# Zoom projection lens with a diffractive surface, 48.45 to 62.03 mm

- lens: US6639737B2/embodiment-6
- source: US6639737B2
- example: Numerical Embodiment 6, in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- f_number: 1.7
- half_field_deg: 26.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for projectors, with a weak diffractive surface in the second group to correct the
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
- Half field: 26.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d12 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|
| 1 | 2500 | 19.2 | 21.82 | 6.26 | 13.21 | 0.7 |
| 2 | 2500 | 14.84 | 21.15 | 8.47 | 13 | 3.74 |
| 3 | 2500 | 3.69 | 17.71 | 16.76 | 12.33 | 10.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 314.866 | 5.2 | 1.83400 / 37.2 |  |
| 2 | -1014.097 | 0.3 | air |  |
| 3 | 127.773 | 3.2 | 1.48749 / 70.2 |  |
| 4 | 40.765 | 17.03 | air |  |
| 5 | -76.844 | 2.7 | 1.51633 / 64.1 |  |
| 6 | 393.363 | d6 | air |  |
| 7 | -260.144 | 2.5 | 1.80518 / 25.4 |  |
| 8 | 101.583 | 3.62 | air |  |
| 9 | -2012.547 | 6.8 | 1.83400 / 37.2 |  |
| 10 | -75.563 | 0.4 | air |  |
| 11 | 50.991 | 9.4 | 1.74400 / 44.8 |  |
| 12 | -703.556 | d12 | air | diffractive |
| 13 | infinity | 0.4 | air | aperture stop |
| 14 | -242.322 | 6.1 | 1.69680 / 55.5 |  |
| 15 | -31.956 | 1.8 | 1.83400 / 37.2 |  |
| 16 | -73.514 | d16 | air |  |
| 17 | 87.211 | 1.5 | 1.60311 / 60.6 |  |
| 18 | 38.077 | d18 | air |  |
| 19 | -24.213 | 2.2 | 1.69895 / 30.1 |  |
| 20 | 108.491 | 13.6 | 1.48749 / 70.2 |  |
| 21 | -34.478 | 0.26 | air |  |
| 22 | -602668 | 8.9 | 1.72000 / 50.2 |  |
| 23 | -68.626 | d23 | air |  |
| 24 | 124.459 | 10.4 | 1.72000 / 50.2 |  |
| 25 | -125.804 | 10 | air |  |
| 26 | infinity | 45 | 1.51633 / 64.1 |  |
| 27 | infinity | 0 | air |  |
| 28 | infinity | 0.7 | 1.76000 / 55.0 |  |
| 29 | infinity | 0 | air |  |
| 30 | infinity | 0.2 | 1.50000 / 65.0 |  |
| 31 | infinity | 0 | air |  |
| 32 | infinity | 2.3 | 1.49000 / 65.0 |  |
| 33 | infinity | 9.38 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 |
|---|---|---|
| 12 | 1.61865E-05 | -6.03857E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.45 | mm | 0.1938 | printed | table header and table of the spaces |
| f_2 | focal length | position 2 | 51.73 | mm | 0.1938 | printed | table header and table of the spaces |
| f_3 | focal length | position 3 | 62.03 | mm | 0.1938 | printed | table header and table of the spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths follow from the table only with the diffractive surface; without it they are
  48.48 to 62.10 mm.
- The distance from the last surface to the panel is not printed. The value here is the image place
  for the screen at 2.5 m; a far screen gives 8.46 mm in all positions.
- The field is that of the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
