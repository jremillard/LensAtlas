# Zoom lens, 18 elements, 96.7 mm, f/2.09

- lens: US4871240A/embodiment-2-97-mm
- source: US4871240A
- example: Embodiment 2, zoom position 96.7 mm in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 96.7
- f_number: 2.09
- half_field_deg: 3.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system having a lens unit with a
variable refractive power". It has 18 elements with spherical surfaces only. The focal length is
96.7 mm at f/2.09, with a half field of 3.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.819 | 2.65 | 1.80518 / 25.4 | element 1 |
| 2 | 47.457 | 9.95 | 1.51633 / 64.1 | element 2 |
| 3 | -165.529 | 0.15 | air |  |
| 4 | 45.047 | 6.1 | 1.60311 / 60.7 | element 3 |
| 5 | 282.535 | 32.4492 | air |  |
| 6 | 208.567 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 18.282 | 4.37 | air |  |
| 8 | -22.696 | 1.1 | 1.6968 / 55.5 | element 5 |
| 9 | 22.696 | 3.2 | 1.84666 / 23.9 | element 6 |
| 10 | -421.934 | 2.9282 | air |  |
| 11 | -26.413 | 1.1 | 1.6968 / 55.5 | element 7 |
| 12 | -219.338 | 2.7 | air |  |
| 13 | infinity | 1.3 | air | stop |
| 14 | 97.936 | 5.2 | 1.6968 / 55.5 | element 8 |
| 15 | -25.605 | 0.1 | air |  |
| 16 | 33.769 | 4 | 1.6968 / 55.5 | element 9 |
| 17 | -154.198 | 2.13 | air |  |
| 18 | -28.657 | 1.4 | 1.80518 / 25.4 | element 10 |
| 19 | 214.951 | 0.1 | air |  |
| 20 | 22.532 | 5.17 | 1.63854 / 55.4 | element 11 |
| 21 | -125.382 | 12.68 | air |  |
| 22 | 95.214 | 1.2 | 1.7725 / 49.6 | element 12 |
| 23 | 16.772 | 1.21 | air |  |
| 24 | 26.094 | 3.15 | 1.72342 / 38 | element 13 |
| 25 | infinity | 3.32 | air |  |
| 26 | -10.31489 | 3 | 1.509 / 34.7 | element 14 |
| 27 | infinity | 2 | 1.80518 / 25.4 | element 15 |
| 28 | 16.826 | 1.57 | air |  |
| 29 | 48.233 | 3.4 | 1.7725 / 49.6 | element 16 |
| 30 | -46.395 | 0.1 | air |  |
| 31 | 14.787 | 5 | 1.7725 / 49.6 | element 17 |
| 32 | -165.466 | 2 | air |  |
| 33 | infinity | 6 | 1.51633 / 64.1 | element 18 |
| 34 | infinity | 2.11888 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 96.7 | mm | 0.387 | printed | Embodiment 2, zoom position 96.7 mm in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 96.272). The
  printed focal length is rounded.
- The patent has a lens of soft material whose surface is pressed into another curvature while
  zooming (surface 26), so each zoom position is a lens of its own here.
- The text prints l1 at the longest focal length as 82.4492. It is 32.4492, the same as at the
  middle position.
- The index of the block at the end is printed as 1.511633 in some tables; it is 1.51633 (ν 64.1).
- The table was read by an AI from the text of the patent and traced before it was taken.
