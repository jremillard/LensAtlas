# Zoom lens, 16 elements, 1 to 7.609 mm, f/1.4

- lens: US4230398A/example-3
- source: US4230398A
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.609
- f_number: 1.4
- half_field_deg: 25 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 1 to 7.609 mm at f/1.4, with a half field of 25 to 3.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 21. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 25 | 0.246 | 4.77 | 0.33 | 1.215208 |
| 2 | 3.436 | 1.4 | not given | 3.449 | 1.168 | 0.73 | 1.216825 |
| 3 | 7.609 | 1.4 | 3.5 | 4.61 | 0.406 | 0.33 | 1.225646 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.306 | 0.364 | 1.80518 / 25.4 | element 1 |
| 2 | 6.179 | 0.409 | air |  |
| 3 | 6.639 | 1.43 | 1.60311 / 60.7 | element 2 |
| 4 | -15.984 | 0.013 | air |  |
| 5 | 5.119 | 0.689 | 1.60311 / 60.7 | element 3 |
| 6 | 10.986 | d6 | air |  |
| 7 | 6.339 | 0.13 | 1.744 / 44.8 | element 4 |
| 8 | 1.766 | 0.604 | air |  |
| 9 | -2.332 | 0.13 | 1.65844 / 50.9 | element 5 |
| 10 | 2.332 | 0.429 | 1.80518 / 25.4 | element 6 |
| 11 | -206.861 | d11 | air |  |
| 12 | -2.838 | 0.117 | 1.6935 / 53.3 | element 7 |
| 13 | 10.546 | 0.195 | 1.80518 / 25.4 | element 8 |
| 14 | -79.901 | d14 | air |  |
| 15 | -19.296 | 0.26 | 1.60311 / 60.7 | element 9 |
| 16 | -4.609 | 0.013 | air |  |
| 17 | 6.787 | 0.364 | 1.60311 / 60.7 | element 10 |
| 18 | -6.787 | 0.13 | air |  |
| 19 | infinity | 1.43 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.806 | air |  |
| 21 | 3.599 | 0.399 | 1.60311 / 60.7 | element 11 |
| 22 | 349.688 | 0.024 | air |  |
| 23 | 4.403 | 0.411 | 1.60311 / 60.7 | element 12 |
| 24 | -17.035 | 0.11 | air |  |
| 25 | -4.185 | 0.13 | 1.80518 / 25.4 | element 13 |
| 26 | 7.739 | 1.434 | air |  |
| 27 | 9.492 | 0.444 | 1.6485 / 53 | element 14 |
| 28 | -2.812 | 0.019 | air |  |
| 29 | 3.441 | 0.38 | 1.63636 / 35.4 | element 15 |
| 30 | -5.82 | 0.052 | air |  |
| 31 | -3.074 | 0.13 | 1.80518 / 25.4 | element 16 |
| 32 | 11.022 | 0.087 | air |  |
| 33 | infinity | 0.884 | 1.63854 / 55.4 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 3.436 | mm | 0.0137 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 7.609 | mm | 0.0304 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is in front of the basic objective V, which begins with surface 21.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 3.4221), `f_3`
  (calculated 7.55586). The printed spaces are rounded.
- Corrected on 2026-12-30: the thickness of surface 5 is 0.689; the patent prints 0.68. US4240698A
  prints the same lens with 0.689. Only then do the printed focal lengths 3.436 and 7.609 come out
  (3.4358 and 7.6074 instead of 3.4221 and 7.5559).
- Corrected on 2026-12-30: the Abbe number of surface 12 is 53.3; the patent prints 43.3. US4240698A
  prints the same lens with 53.3, and nearly all other patents in LensAtlas with this index print
  53.2 to 53.4.
