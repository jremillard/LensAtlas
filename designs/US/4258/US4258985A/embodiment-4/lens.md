# Camera lens, 9 elements, 100 mm, f/2

- lens: US4258985A/embodiment-4
- source: US4258985A
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type wide angle
lens system". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/2,
with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 7.25 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7518.8 | 13.5 | 1.6935 / 53.61 | element 1 |
| 2 | -1494.77 | 0.52 | air |  |
| 3 | 117.92 | 6 | 1.511 / 60.49 | element 2 |
| 4 | 54.21 | 12 | air |  |
| 5 | 115 | 6 | 1.5111 / 60.49 | element 3 |
| 6 | 52.66 | 30.72 | air |  |
| 7 | 112.26 | 14 | 1.762 / 40.38 | element 4 |
| 8 | 694.93 | 4 | air |  |
| 9 | 1254.71 | 22 | 1.762 / 40.38 | element 5 |
| 10 | -217.3 | 14.5 | air |  |
| 11 | -427.72 | 10.97 | 1.7495 / 50.41 | element 6 |
| 12 | -89.36 | 8.6 | air |  |
| 13 | -74.06 | 10.65 | 1.8052 / 25.21 | element 7 |
| 14 | 192.94 | 7 | air |  |
| 15 | -233.15 | 11.5 | 1.7725 / 50.14 | element 8 |
| 16 | -75.97 | 0.52 | air |  |
| 17 | 1956.95 | 12.5 | 1.6968 / 55.8 | element 9 |
| 18 | -141.52 | 128.9414 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the first positive meniscus lens (L5) stands next to the aperture stop,
  on its image side. The place in the space is not printed.
- The patent divides the thick fourth lens in two here; the added surfaces are numbered 7' and 7''
  in the patent, so the numbers behind them are higher here.
- The table was read by an AI from the text of the patent and traced before it was taken.
