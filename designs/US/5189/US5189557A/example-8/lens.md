# Zoom lens, 19 elements, 36 to 342.49 mm, f/3.4 to 5.7

- lens: US5189557A/example-8
- source: US5189557A
- example: Example 8 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 342.49
- f_number: 3.4 to 5.7
- half_field_deg: 31 to 3.61
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification range zoom lens".
It has 19 elements with spherical surfaces only. The focal length is 36 to 342.49 mm at f/3.4 to
5.7, with a half field of 31 to 3.61 degrees. The table gives 3 positions.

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
| 1 | 36 | 3.4 | 31 | 2.08 | 37.04 | 3.36 | 19.32 | 15.35 | 41.0324 |
| 2 | 136.17 | not given | 9.03 | 48.12 | 14.23 | 14.82 | 7.29 | 19.24 | 60.01425 |
| 3 | 342.49 | 5.7 | 3.61 | 72.38 | 3.24 | 19.83 | 1.74 | 2.01 | 88.44646 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.454 | 3 | 1.834 / 37.2 | element 1 |
| 2 | 76.161 | 9 | 1.497 / 81.6 | element 2 |
| 3 | -535 | 0.2 | air |  |
| 4 | 73.208 | 6.8 | 1.497 / 81.6 | element 3 |
| 5 | 688.044 | d5 | air |  |
| 6 | 4487.277 | 1.9 | 1.83481 / 42.7 | element 4 |
| 7 | 29.607 | 6.4 | air |  |
| 8 | -79.843 | 1.5 | 1.804 / 46.6 | element 5 |
| 9 | 92.957 | 1 | air |  |
| 10 | 51.272 | 5.5 | 1.84666 / 23.9 | element 6 |
| 11 | -53.214 | 0.8 | air |  |
| 12 | -50.955 | 1.5 | 1.804 / 46.6 | element 7 |
| 13 | 93.576 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 76.26 | 3.3 | 1.60311 / 60.7 | element 8 |
| 16 | -77.588 | 0.2 | air |  |
| 17 | 37.128 | 5.2 | 1.48749 / 70.2 | element 9 |
| 18 | -63.248 | 1.5 | 1.84666 / 23.9 | element 10 |
| 19 | 260.156 | d19 | air |  |
| 20 | -46.686 | 1.5 | 1.70154 / 41.2 | element 11 |
| 21 | 36.228 | 3.8 | 1.84666 / 23.9 | element 12 |
| 22 | 375.421 | d22 | air |  |
| 23 | -93.888 | 3.6 | 1.5725 / 57.8 | element 13 |
| 24 | -34.97 | 0.2 | air |  |
| 25 | 132.184 | 3.5 | 1.56384 / 60.7 | element 14 |
| 26 | -87.468 | 0.2 | air |  |
| 27 | 47.029 | 7 | 1.497 / 81.6 | element 15 |
| 28 | -33.76 | 1.8 | 1.834 / 37.2 | element 16 |
| 29 | 1534.687 | d29 | air |  |
| 30 | 319.747 | 1.5 | 1.804 / 46.6 | element 17 |
| 31 | 47.717 | 2 | air |  |
| 32 | 311.32 | 1.5 | 1.7725 / 49.6 | element 18 |
| 33 | 85.055 | 3 | 1.78472 / 25.7 | element 19 |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 136.17 | mm | 0.545 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 342.49 | mm | 1.37 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the glass 1.77250 / 49.6 beside surface 31. It belongs to surface 32, as in
  example 5. The index 1.46700 of the second lens is read as 1.49700, the glass of the other
  examples with the same Abbe number 81.6. Only then do the printed focal lengths follow.
- The text prints the field for the wide end only. The other half fields follow from the same
  picture height, 21.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
