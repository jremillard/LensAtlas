# Macro lens, f/2.8, 12 elements, to life size, embodiment 3

- lens: US6891684B2/embodiment-3
- source: US6891684B2
- example: Third Numerical Embodiment in text.md
- type: macro lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 36.488 to 51.753
- f_number: 2.8
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Canon Kabushiki Kaisha from the patent "Image taking lens system". It has 12
elements with spherical surfaces only. The focal length is 36.488 to 51.753 mm at f/2.8, with a half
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
| 1 | 51.753 | infinity | 2.8 | 11.5 | 1.24705 | 13.06268 | 18.34951 | 0.9371 | 41.27716 |
| 2 | 42.684 | 95.599 | not given | not given | 4.853858 | 9.456024 | 9.309686 | 9.519019 | 41.73504 |
| 3 | 36.488 | 48.931 | not given | not given | 9.898873 | 4.39846 | 0.439465 | 17.4228 | 42.70729 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.67735 | 1.8368 | 1.612716 / 58.72 | element 1 |
| 2 | 22.57346 | 9.58301 | air |  |
| 3 | 60.27003 | 4 | 1.804398 / 39.59 | element 2 |
| 4 | -78.90792 | 0.14868 | air |  |
| 5 | 35.74925 | 4.03565 | 1.651597 / 58.55 | element 3 |
| 6 | -48.29254 | 1.84764 | 1.84666 / 23.78 | element 4 |
| 7 | 543.79648 | d7 | air |  |
| 8 | -878.88216 | 1.17437 | 1.882997 / 40.76 | element 5 |
| 9 | 28.1888 | 3.58554 | air |  |
| 10 | -29.85656 | 2 | 1.639999 / 60.07 | element 6 |
| 11 | 31.48063 | 6.32752 | 1.834807 / 42.72 | element 7 |
| 12 | -29.80371 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 216.27438 | 3.45184 | 1.603112 / 60.64 | element 8 |
| 15 | -42.4259 | 0.07499 | air |  |
| 16 | 43.41831 | 6.19788 | 1.563839 / 60.67 | element 9 |
| 17 | -38.57082 | 1.12161 | 1.84666 / 23.78 | element 10 |
| 18 | 1121.19301 | d18 | air |  |
| 19 | 124.88978 | 1.13959 | 1.772499 / 49.6 | element 11 |
| 20 | 24.60926 | 1.42352 | air |  |
| 21 | 26.02916 | 3.59768 | 1.761821 / 26.52 | element 12 |
| 22 | 40.26601 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | Third Numerical Embodiment in text.md |
| m_3 | magnification | position 3 | -1 |  | 0.005 | printed | Third Numerical Embodiment in text.md |
| bf_3 | image distance | position 3, object at the distance that gives the magnification -1 | 42.70379 | mm | 0.03 | printed | Third Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading of every embodiment says f = 50. The table gives 51.75 mm for a distant object, so 50
  is a nominal value and is not compared.
- The patent does not print the object distances of positions 2 and 3. They were calculated from the
  printed magnifications.
- Check: the image lies 126.42, 126.42 and 126.41 mm behind surface 1 at the three positions, so the
  film stays in place, and at life size its distance from the last surface is the printed 42.7038
  mm. In between the last lens unit moves too.
- The table was read by an AI from the text of the patent and traced before it was taken.
