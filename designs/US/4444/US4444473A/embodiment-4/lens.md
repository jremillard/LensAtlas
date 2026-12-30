# Photographic lens, 6 elements, 100 mm, f/2

- lens: US4444473A/embodiment-4
- source: US4444473A
- example: Embodiment 4 in text.md
- type: photographic lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Minolta Camera Kabushiki Kaisha from the patent "Gauss type lens system". It
has 6 elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of
23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 11.4 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.85 | 9.25 | 1.7495 / 50.1 | element 1 |
| 2 | 251.49 | 0.3 | air |  |
| 3 | 39.22 | 6.36 | 1.671 / 51.8 | element 2 |
| 4 | 65.06 | 3.74 | air |  |
| 5 | 101.79 | 2.56 | 1.6727 / 32.2 | element 3 |
| 6 | 26.07 | 22.8 | air |  |
| 7 | -29.6 | 2.04 | 1.6057 / 37.8 | element 4 |
| 8 | 75.16 | 11.19 | 1.6583 / 58.5 | element 5 |
| 9 | -40.55 | 0.3 | air |  |
| 10 | 3667.44 | 6.43 | 1.7352 / 40.9 | element 6 |
| 11 | -71.02 | 72 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 72 | mm | 0.6 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first digit of the index of element 1 is lost in the text (".7495"). It is 1.7495, and with it
  the printed focal length and back focus follow.
- Stop: as in every Gauss type lens it is between the two hollow surfaces. The middle of the space
  is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
