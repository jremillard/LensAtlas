# Macro lens, f/2.8, 12 elements, to life size, embodiment 1

- lens: US6891684B2/embodiment-1
- source: US6891684B2
- example: First Numerical Embodiment in text.md
- type: macro lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 33.205 to 51.754
- f_number: 2.8
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Canon Kabushiki Kaisha from the patent "Image taking lens system". It has 12
elements with spherical surfaces only. The focal length is 33.205 to 51.754 mm at f/2.8, with a half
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
| 1 | 51.754 | infinity | 2.8 | 11.5 | 1.350316 | 13.0166 | 16.80352 | 0.917163 | 37.92331 |
| 2 | 40.278 | 91.165 | not given | not given | 4.79147 | 9.579496 | 8.348689 | 9.284323 | 38.0054 |
| 3 | 33.205 | 43.05 | not given | not given | 10.1534 | 4.212328 | 0.4918 | 17.22968 | 37.9184 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.00772 | 1.99677 | 1.612716 / 58.72 | element 1 |
| 2 | 21.78411 | 9.751 | air |  |
| 3 | 85.78794 | 4 | 1.804398 / 39.59 | element 2 |
| 4 | -72.70214 | 0.15224 | air |  |
| 5 | 32.84808 | 4.91896 | 1.651597 / 58.55 | element 3 |
| 6 | -43.3562 | 1.84959 | 1.84666 / 23.78 | element 4 |
| 7 | 1385.45509 | d7 | air |  |
| 8 | -166.08434 | 1.37137 | 1.882997 / 40.76 | element 5 |
| 9 | 31.31431 | 3.7429 | air |  |
| 10 | -33.54624 | 2 | 1.639999 / 60.07 | element 6 |
| 11 | 31.03576 | 6.53694 | 1.834807 / 42.72 | element 7 |
| 12 | -28.18164 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 213.35815 | 3.16748 | 1.603112 / 60.64 | element 8 |
| 15 | -47.37145 | 0.3955 | air |  |
| 16 | 40.25073 | 5.5967 | 1.563839 / 60.67 | element 9 |
| 17 | -37.0585 | 1.18309 | 1.84666 / 23.78 | element 10 |
| 18 | -1788.00383 | d18 | air |  |
| 19 | 221.14268 | 1.17844 | 1.772499 / 49.6 | element 11 |
| 20 | 24.51316 | 0.63789 | air |  |
| 21 | 24.58988 | 3.36048 | 1.761821 / 26.52 | element 12 |
| 22 | 35.80335 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | First Numerical Embodiment in text.md |
| m_3 | magnification | position 3 | -1 |  | 0.005 | printed | First Numerical Embodiment in text.md |
| bf_3 | image distance | position 3, object at the distance that gives the magnification -1 | 37.91209 | mm | 0.03 | printed | First Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading of every embodiment says f = 50. The table gives 51.75 mm for a distant object, so 50
  is a nominal value and is not compared.
- The patent does not print the object distances of positions 2 and 3. They were calculated from the
  printed magnifications.
- Check: the image lies 121.85, 121.85 and 121.84 mm behind surface 1 at the three positions, so the
  film stays in place, and at life size its distance from the last surface is the printed 37.9121
  mm. The last lens unit stands still or nearly so.
- The table was read by an AI from the text of the patent and traced before it was taken.
