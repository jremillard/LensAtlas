# Zoom lens, 19 elements, 36 to 342.5 mm, f/3.4 to 5.7

- lens: US5189557A/example-1
- source: US5189557A
- example: Example 1 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 342.5
- f_number: 3.4 to 5.7
- half_field_deg: 31 to 3.61
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification range zoom lens".
It has 19 elements with spherical surfaces only. The focal length is 36 to 342.5 mm at f/3.4 to 5.7,
with a half field of 31 to 3.61 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d29 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.4 | 31 | 2.09 | 37.04 | 3.45 | 18.69 | 14.4 | 42.53339 |
| 2 | 135.78 | not given | 9.05 | 48.13 | 14.23 | 14.43 | 7.14 | 18.24 | 61.57793 |
| 3 | 342.5 | 5.7 | 3.61 | 72.39 | 3.24 | 19.19 | 1.84 | 2.28 | 88.73765 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.45 | 3 | 1.834 / 37.2 | element 1 |
| 2 | 76.152 | 9 | 1.497 / 81.6 | element 2 |
| 3 | -537.229 | 0.2 | air |  |
| 4 | 73.104 | 6.8 | 1.497 / 81.6 | element 3 |
| 5 | 702.421 | d5 | air |  |
| 6 | 4226.25 | 1.9 | 1.83481 / 42.7 | element 4 |
| 7 | 29.462 | 6.4 | air |  |
| 8 | -80.4 | 1.5 | 1.804 / 46.6 | element 5 |
| 9 | 94.435 | 1 | air |  |
| 10 | 50.436 | 5.5 | 1.84666 / 23.9 | element 6 |
| 11 | -52.893 | 0.8 | air |  |
| 12 | -50.059 | 1.5 | 1.804 / 46.6 | element 7 |
| 13 | 91.811 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 76.029 | 3.3 | 1.60311 / 60.7 | element 8 |
| 16 | -77.554 | 0.2 | air |  |
| 17 | 36.766 | 5.2 | 1.48749 / 70.2 | element 9 |
| 18 | -62.813 | 1.5 | 1.84666 / 23.9 | element 10 |
| 19 | 226.016 | d19 | air |  |
| 20 | -46.308 | 1.5 | 1.70154 / 41.2 | element 11 |
| 21 | 36.025 | 3.8 | 1.84666 / 23.9 | element 12 |
| 22 | 376.495 | d22 | air |  |
| 23 | -93.921 | 3.6 | 1.5725 / 57.8 | element 13 |
| 24 | -34.975 | 0.2 | air |  |
| 25 | 133.065 | 3.5 | 1.56384 / 60.7 | element 14 |
| 26 | -88.913 | 0.2 | air |  |
| 27 | 46.989 | 7 | 1.497 / 81.6 | element 15 |
| 28 | -33.873 | 1.8 | 1.834 / 37.2 | element 16 |
| 29 | -1443.511 | d29 | air |  |
| 30 | 362.189 | 1.5 | 1.804 / 46.6 | element 17 |
| 31 | 45.926 | 2 | air |  |
| 32 | 274.615 | 1.5 | 1.7725 / 49.6 | element 18 |
| 33 | 87.145 | 3 | 1.78472 / 25.7 | element 19 |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 135.78 | mm | 0.543 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 342.5 | mm | 1.37 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the glass 1.77250 / 49.6 beside surface 31. It belongs to surface 32, as in
  example 5; only then do the printed focal lengths follow.
- The text prints the field for the wide end only. The other half fields follow from the same
  picture height, 21.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
