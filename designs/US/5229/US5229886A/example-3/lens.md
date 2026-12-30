# Zoom lens, 12 elements, 6.13 to 23.04 mm, f/3 to 2.1

- lens: US5229886A/example-3
- source: US5229886A
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.13 to 23.04
- f_number: 3 to 2.1
- half_field_deg: 7.9 to 27.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 6.13 to 23.04 mm at f/3 to 2.1, with a half field of 7.9 to 27.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 23.04 | 3 | 7.9 | 0.54 | 9.3 | 1.03 | 9.6 | 8.030285 |
| 2 | 13.99 | not given | not given | 3.86 | 4.8 | 5.53 | 5.1 | 7.999615 |
| 3 | 6.13 | 2.1 | 27.55 | 16.17 | 0.3 | 10.03 | 0.6 | 7.979732 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.94 | 0.72 | 1.7725 / 49.6 | element 1 |
| 2 | 7.65 | 2.04 | air |  |
| 3 | -30.38 | 0.72 | 1.7725 / 49.6 | element 2 |
| 4 | 16.88 | 0.12 | air |  |
| 5 | 11.83 | 1.44 | 1.80518 / 25.4 | element 3 |
| 6 | 20.68 | d6 | air |  |
| 7 | 22.37 | 0.72 | 1.80518 / 25.4 | element 4 |
| 8 | 10.08 | 0.06 | air |  |
| 9 | 10.52 | 2.76 | 1.6968 / 55.5 | element 5 |
| 10 | -14.9 | 0.06 | air |  |
| 11 | 9.98 | 1.44 | 1.6968 / 55.5 | element 6 |
| 12 | 19.93 | d12 | air |  |
| 13 | infinity | 0.6 | air |  |
| 14 | -15.97 | 1.2 | 1.78472 / 25.7 | element 7 |
| 15 | -8.87 | 0.72 | 1.60311 / 60.7 | element 8 |
| 16 | 12.82 | d16 | air |  |
| 17 | 18.7 | 0.72 | 1.80518 / 25.4 | element 9 |
| 18 | 7.37 | 0.12 | air |  |
| 19 | 7.84 | 2.16 | 1.58913 / 61.2 | element 10 |
| 20 | -17.3 | d20 | air |  |
| 21 | 20.49 | 2.16 | 1.65844 / 50.9 | element 11 |
| 22 | -7.57 | 0.72 | 1.56732 / 42.8 | element 12 |
| 23 | 99.35 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.04 | mm | 0.0922 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 13.99 | mm | 0.056 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 6.13 | mm | 0.0245 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
