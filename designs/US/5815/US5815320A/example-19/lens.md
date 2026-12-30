# Zoom lens, 9 elements, 39.33 to 111.52 mm, f/3.97 to 8.44

- lens: US5815320A/example-19
- source: US5815320A
- example: Example 19 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 111.52
- f_number: 3.97 to 8.44
- half_field_deg: 28.85 to 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 39.33 to 111.52 mm at f/3.97 to 8.44, with a half field of 28.85
to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39.33 | 3.97 | 28.85 | 2.9 | 3.28 | 15.17 | 6.083592 |
| 2 | 66.41 | not given | not given | 13.56 | 2.53 | 6.89 | 25.69073 |
| 3 | 111.52 | 8.44 | 11 | 25.46 | 0.9 | 1.08 | 54.96783 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.2 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 25.773 | 0.7 | air |  |
| 3 | 23.262 | 2.2 | 1.48749 / 70.2 | element 2 |
| 4 | 77.729 | d4 | air |  |
| 5 | infinity | 3.15 | air | stop |
| 6 | -12.954 | 2.09 | 1.51633 / 64.2 | element 3 |
| 7 | -32.704 | 1.6 | air |  |
| 8 | -48.8 | 1.8 | 1.72825 / 28.5 | element 4 |
| 9 | -19.647 | d9 | air |  |
| 10 | 33.349 | 1.1 | 1.84666 / 23.8 | element 5 |
| 11 | 15.041 | 4 | 1.58913 / 61.2 | element 6 |
| 12 | -35.709 | d12 | air |  |
| 13 | -27.5 | 2.8 | 1.84666 / 23.8 | element 7 |
| 14 | -18.907 | 0.15 | air |  |
| 15 | -29.649 | 1.4 | 1.713 / 53.8 | element 8 |
| 16 | -81.659 | 4.25 | air |  |
| 17 | -18.302 | 1.7 | 1.7432 / 49.3 | element 9 |
| 18 | -125.129 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | Example 19 in text.md |
| f_2 | focal length | position 2 | 66.41 | mm | 0.266 | printed | Example 19 in text.md |
| f_3 | focal length | position 3 | 111.52 | mm | 0.446 | printed | Example 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
