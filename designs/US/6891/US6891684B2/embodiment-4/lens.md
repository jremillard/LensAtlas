# Macro lens, f/2.8, 12 elements, to life size, embodiment 4

- lens: US6891684B2/embodiment-4
- source: US6891684B2
- example: Fourth Numerical Embodiment in text.md
- type: macro lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 37.76 to 60
- f_number: 2.8
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Canon Kabushiki Kaisha from the patent "Image taking lens system". It has 12
elements with spherical surfaces only. The focal length is 37.76 to 60 mm at f/2.8, with a half
field of 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d7 | d12 | d13 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 60 | infinity | 2.8 | 11.5 | 1.38246 | 12.98057 | 17.15679 | 0.93291 | 44.82858 |
| 2 | 46.317 | 108.352 | not given | not given | 4.371874 | 9.991211 | 8.413058 | 9.142834 | 45.3624 |
| 3 | 37.76 | 51.87 | not given | not given | 9.029904 | 5.333271 | 0.858992 | 17.26707 | 44.79237 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.9556 | 1.99187 | 1.612716 / 58.72 | element 1 |
| 2 | 23.39728 | 8.75644 | air |  |
| 3 | 101.97027 | 4 | 1.804398 / 39.59 | element 2 |
| 4 | -72.34949 | 0.68904 | air |  |
| 5 | 33.83231 | 5.1559 | 1.651597 / 58.55 | element 3 |
| 6 | -46.82644 | 1.8495 | 1.84666 / 23.78 | element 4 |
| 7 | -9245.25134 | d7 | air |  |
| 8 | -179.79613 | 1.36572 | 1.882997 / 40.76 | element 5 |
| 9 | 32.27252 | 4.1531 | air |  |
| 10 | -32.62375 | 2 | 1.639999 / 60.07 | element 6 |
| 11 | 34.19271 | 7.06762 | 1.834807 / 42.72 | element 7 |
| 12 | -29.04183 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 306.99026 | 3.52797 | 1.603112 / 60.64 | element 8 |
| 15 | -45.2244 | 0.45673 | air |  |
| 16 | 41.7108 | 5.18931 | 1.563839 / 60.67 | element 9 |
| 17 | -41.78514 | 1.17942 | 1.84666 / 23.78 | element 10 |
| 18 | 1196.39387 | d18 | air |  |
| 19 | 235.02405 | 1.1846 | 1.772499 / 49.6 | element 11 |
| 20 | 24.53977 | 1.23699 | air |  |
| 21 | 25.46594 | 3.37421 | 1.761821 / 26.52 | element 12 |
| 22 | 38.5115 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | Fourth Numerical Embodiment in text.md |
| m_3 | magnification | position 3 | -1 |  | 0.005 | printed | Fourth Numerical Embodiment in text.md |
| bf_3 | image distance | position 3, object at the distance that gives the magnification -1 | 44.79209 | mm | 0.03 | printed | Fourth Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading of every embodiment says f = 50. The table gives 60.00 mm for a distant object, so 50
  is a nominal value and is not compared.
- The patent does not print the object distances of positions 2 and 3. They were calculated from the
  printed magnifications.
- Check: the image lies 130.46, 130.46 and 130.46 mm behind surface 1 at the three positions, so the
  film stays in place, and at life size its distance from the last surface is the printed 44.7921
  mm. In between the last lens unit moves too.
- The table was read by an AI from the text of the patent and traced before it was taken.
