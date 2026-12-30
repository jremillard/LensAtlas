# Camera lens, 13 elements, 1 mm, f/2

- lens: US4348085A/embodiment-3
- source: US4348085A
- example: Third Embodiment in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Inverted telephoto type wide angle lens". It
has 13 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field of
47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0515 behind surface 15, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.284 | 0.196 | 1.6172 / 54 | element 1 |
| 2 | 8.018 | 0.005 | air |  |
| 3 | 2.026 | 0.093 | 1.79877 / 44.3 | element 2 |
| 4 | 0.98 | 0.108 | air |  |
| 5 | 1.181 | 0.078 | 1.79877 / 44.3 | element 3 |
| 6 | 0.858 | 0.184 | air |  |
| 7 | 1.934 | 0.088 | 1.74443 / 49.4 | element 4 |
| 8 | 1.121 | 0.187 | air |  |
| 9 | 271.649 | 0.074 | 1.79877 / 44.3 | element 5 |
| 10 | 1.074 | 0.882 | 1.58144 / 40.8 | element 6 |
| 11 | -2.589 | 0.005 | air |  |
| 12 | 1.412 | 0.064 | 1.6968 / 55.6 | element 7 |
| 13 | 0.926 | 0.103 | air |  |
| 14 | 1.076 | 0.309 | 1.60562 / 43.9 | element 8 |
| 15 | -10.455 | 0.103 | air |  |
| 16 | -49.02 | 0.24 | 1.75692 / 31.7 | element 9 |
| 17 | -1.287 | 0.093 | air |  |
| 18 | -1.065 | 0.534 | 1.713 / 53.9 | element 10 |
| 19 | -0.94 | 0.039 | 1.80518 / 25.5 | element 11 |
| 20 | 2.428 | 0.078 | air |  |
| 21 | -11.176 | 0.167 | 1.713 / 53.9 | element 12 |
| 22 | -1.181 | 0.005 | air |  |
| 23 | 6.029 | 0.176 | 1.60311 / 60.7 | element 13 |
| 24 | -2.194 | 1.931 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Third Embodiment in text.md |
| bf | paraxial focus from the last surface |  | 1.931 | mm | 0.006 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full field is printed as "940" and read as 94 degrees, as in the other embodiments.
- The patent leaves out numbers 11 to 13. Here the surfaces are counted through, so the later
  numbers are three lower than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
