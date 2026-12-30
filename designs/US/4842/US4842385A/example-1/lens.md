# Zoom lens, 13 elements, 76.84 to 189.52 mm, f/4.6

- lens: US4842385A/example-1
- source: US4842385A
- example: Example 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.84 to 189.52
- f_number: 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 76.84 to 189.52 mm at f/4.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d8 | d23 |
|---|---|---|---|---|---|
| 1 | 76.84 | 4.6 | 1.16 | 18.68 | 49.62455 |
| 2 | 102.25 | 4.6 | 26.51 | 15.82 | 48.70661 |
| 3 | 189.52 | 4.6 | 63.38 | 5.11 | 43.04718 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.18 | 2.42 | 1.80518 / 25.4 | element 1 |
| 2 | 43.88 | 10.45 | 1.58267 / 46.4 | element 2 |
| 3 | -294.75 | d3 | air |  |
| 4 | -584.03 | 1.28 | 1.7725 / 49.6 | element 3 |
| 5 | 50.01 | 1.78 | air |  |
| 6 | -52.8 | 2.01 | 1.7725 / 49.6 | element 4 |
| 7 | 28.93 | 3.38 | 1.84666 / 23.9 | element 5 |
| 8 | 198.07 | d8 | air |  |
| 9 | 214.01 | 3.9 | 1.60729 / 49.2 | element 6 |
| 10 | -42.52 | 0.2 | air |  |
| 11 | 40.91 | 5.18 | 1.51742 / 52.4 | element 7 |
| 12 | -32.9 | 1.44 | 1.80518 / 25.4 | element 8 |
| 13 | 357.44 | 1 | air |  |
| 14 | infinity | 23.93 | air | stop |
| 15 | 97.29 | 3.79 | 1.53256 / 45.9 | element 9 |
| 16 | -83.34 | 0.1 | air |  |
| 17 | 113.55 | 1.9 | 1.7859 / 44.2 | element 10 |
| 18 | 36.07 | 3.47 | 1.56732 / 42.8 | element 11 |
| 19 | 138.27 | 10.65 | air |  |
| 20 | -374.98 | 3.53 | 1.65844 / 50.9 | element 12 |
| 21 | -43.35 | 10.85 | air |  |
| 22 | -24.92 | 2.39 | 1.62374 / 47.1 | element 13 |
| 23 | 3882.89 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.84 | mm | 0.307 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 102.25 | mm | 0.409 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 189.52 | mm | 0.758 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 76.347), `f_2`
  (calculated 101.63), `f_3` (calculated 188.37). The focal lengths of all five lens groups come out
  as printed, within 0.1 %. The printed values may belong to the object distance of 5 m.
- N6 is printed as 1.860729. It is read as 1.60729, which gives the printed focal length of the
  third group (50.50 mm).
- The patent prints a back focus of 49.39 mm for an object at 5 m. The table gives 50.8 mm for it,
  constant within 0.4 mm over the zoom range.
- Surface 14 is printed with a radius of 0.0. It is a plane without glass, taken as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
