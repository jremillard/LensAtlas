# Zoom lens, 17 elements, 96.667 mm, f/2.09

- lens: US4871240A/embodiment-4-97-mm
- source: US4871240A
- example: Embodiment 4, zoom position 96.667 mm in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 96.667
- f_number: 2.09
- half_field_deg: 3.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system having a lens unit with a
variable refractive power". It has 17 elements with spherical surfaces only. The focal length is
96.667 mm at f/2.09, with a half field of 3.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.124 | 2.64 | 1.80518 / 25.4 | element 1 |
| 2 | 48.003 | 9.91 | 1.51633 / 64.1 | element 2 |
| 3 | -156.161 | 0.15 | air |  |
| 4 | 44.569 | 6.7 | 1.60311 / 60.7 | element 3 |
| 5 | 278.099 | 32.6 | air |  |
| 6 | 359.238 | 1.25 | 1.7725 / 49.6 | element 4 |
| 7 | 19.227 | 5.12 | air |  |
| 8 | -24.902 | 1.1 | 1.6968 / 55.5 | element 5 |
| 9 | 20.535 | 3.23 | 1.84666 / 23.9 | element 6 |
| 10 | 596.677 | 2.3 | air |  |
| 11 | 92.858 | 1.65 | 1.4059 / 52.5 | element 7 |
| 12 | infinity | 1.3 | 1.72 / 43.7 | element 8 |
| 13 | 89.127 | 1.84 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 100.795 | 3.05 | 1.6968 / 55.5 | element 9 |
| 16 | -65.273 | 0.1 | air |  |
| 17 | 36.874 | 3.9 | 1.6968 / 55.5 | element 10 |
| 18 | -87.762 | 1.65 | air |  |
| 19 | -35.086 | 2.62 | 1.84666 / 23.9 | element 11 |
| 20 | -111.432 | 0.1 | air |  |
| 21 | 124.614 | 4.32 | 1.62299 / 58.2 | element 12 |
| 22 | -56.676 | 19.82 | air |  |
| 23 | 43.947 | 3 | 1.509 / 34.7 | element 13 |
| 24 | infinity | 2.57 | 1.84666 / 23.9 | element 14 |
| 25 | 10.8 | 2.37 | air |  |
| 26 | -2269.745 | 2.55 | 1.53172 / 48.9 | element 15 |
| 27 | -41.029 | 0.1 | air |  |
| 28 | 12.531 | 5.84 | 1.64328 / 47.9 | element 16 |
| 29 | -254.122 | 3.29 | air |  |
| 30 | infinity | 6 | 1.51633 / 64.1 | element 17 |
| 31 | infinity | -0.008442604 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 96.667 | mm | 0.387 | printed | Embodiment 4, zoom position 96.667 mm in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has a lens of soft material whose surface is pressed into another curvature while
  zooming (surfaces 11 and 23), so each zoom position is a lens of its own here.
- A second set of radii for surface 11, for an object 1 m away, is in the text and is not used here:
  the lens focuses with that surface.
- The index of the block at the end is printed as 1.511633 in some tables; it is 1.51633 (ν 64.1).
- The table was read by an AI from the text of the patent and traced before it was taken.
