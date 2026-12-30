# Camera lens, 9 elements, 100 mm, f/2

- lens: US4258985A/embodiment-3
- source: US4258985A
- example: Embodiment 3 in text.md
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
- Stop: 7.25 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2134.43 | 13.5 | 1.6935 / 53.61 | element 1 |
| 2 | -2066.01 | 0.52 | air |  |
| 3 | 131.97 | 6 | 1.5168 / 64.22 | element 2 |
| 4 | 56 | 12 | air |  |
| 5 | 121.73 | 6 | 1.5168 / 64.22 | element 3 |
| 6 | 53.51 | 30.72 | air |  |
| 7 | 98.13 | 31.77 | 1.6975 / 48.32 | element 4 |
| 8 | -110.52 | 9.41 | 1.5176 / 53.59 | element 5 |
| 9 | -338.65 | 14.5 | air |  |
| 10 | -315.46 | 10.97 | 1.6676 / 41.9 | element 6 |
| 11 | -84.17 | 8.6 | air |  |
| 12 | -65.53 | 10.65 | 1.8052 / 25.21 | element 7 |
| 13 | 228.02 | 5.3 | air |  |
| 14 | -261.01 | 11 | 1.757 / 48.04 | element 8 |
| 15 | -71.1 | 0.52 | air |  |
| 16 | 1231.72 | 13 | 1.705 / 55.3 | element 9 |
| 17 | -139.66 | 128.7753 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the first positive meniscus lens (L5) stands next to the aperture stop,
  on its image side. The place in the space is not printed.
- The patent divides the thick fourth lens in two here; the added surfaces are numbered 7' in the
  patent, so the numbers behind them are higher here.
- The table was read by an AI from the text of the patent and traced before it was taken.
