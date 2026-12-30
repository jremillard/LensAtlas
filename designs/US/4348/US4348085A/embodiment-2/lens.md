# Camera lens, 14 elements, 1 mm, f/2

- lens: US4348085A/embodiment-2
- source: US4348085A
- example: Second Embodiment in text.md
- type: camera lens
- elements: 14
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
has 14 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field of
47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.071 behind surface 17, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.431 | 0.27 | 1.50137 / 56.5 | element 1 |
| 2 | 10.292 | 0.005 | air |  |
| 3 | 2.02 | 0.074 | 1.78797 / 47.5 | element 2 |
| 4 | 0.897 | 0.181 | air |  |
| 5 | 1.313 | 0.074 | 1.78797 / 47.5 | element 3 |
| 6 | 0.875 | 0.172 | air |  |
| 7 | 1.792 | 0.074 | 1.74629 / 52.3 | element 4 |
| 8 | 1.141 | 0.196 | air |  |
| 9 | -6.042 | 0.064 | 1.80218 / 46.6 | element 5 |
| 10 | 4.337 | 0.191 | 1.59507 / 35.6 | element 6 |
| 11 | -2.637 | 0.017 | air |  |
| 12 | 17.304 | 0.696 | 1.7552 / 27.5 | element 7 |
| 13 | -8.824 | 0.005 | air |  |
| 14 | 2.127 | 0.054 | 1.6968 / 55.6 | element 8 |
| 15 | 1.147 | 0.103 | air |  |
| 16 | 1.137 | 0.333 | 1.6223 / 53.1 | element 9 |
| 17 | -1.985 | 0.142 | air |  |
| 18 | -3.824 | 0.123 | 1.72342 / 38 | element 10 |
| 19 | -1.261 | 0.083 | air |  |
| 20 | -0.94 | 0.431 | 1.713 / 53.9 | element 11 |
| 21 | -0.9 | 0.162 | 1.79504 / 28.4 | element 12 |
| 22 | 2.463 | 0.076 | air |  |
| 23 | -8.761 | 0.186 | 1.76684 / 45.4 | element 13 |
| 24 | -1.191 | 0.005 | air |  |
| 25 | 3.152 | 0.228 | 1.50032 / 81.9 | element 14 |
| 26 | -2.279 | 1.853 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Second Embodiment in text.md |
| bf | paraxial focus from the last surface |  | 1.853 | mm | 0.006 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 1 is lost in the table of the description. It is taken from the same table in claim 3
  (3.431).
- The patent leaves out number 13. Here the surfaces are counted through, so the later numbers are
  one lower than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
