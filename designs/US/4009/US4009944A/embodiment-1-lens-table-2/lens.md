# Camera lens, 10 elements, 100 mm

- lens: US4009944A/embodiment-1-lens-table-2
- source: US4009944A
- example: Embodiment 1 lens table 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Miniature and large aperture
retrofocus wide-angle lens". It has 10 elements with spherical surfaces only. The focal length is
100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 245.33 | 16.35 | 1.804 / 46.6 | element 1 |
| 2 | 605.14 | 0.41 | air |  |
| 3 | 104.88 | 6.13 | 1.713 / 53.9 | element 2 |
| 4 | 46.64 | 27.15 | air |  |
| 5 | 152.1 | 4.99 | 1.7865 / 50.2 | element 3 |
| 6 | 58.76 | 15.7 | 1.71736 / 29.5 | element 4 |
| 7 | 123.89 | 0.98 | air |  |
| 8 | 73.6 | 4.82 | 1.7859 / 44.1 | element 5 |
| 9 | 52.07 | 17.75 | air |  |
| 10 | 142.49 | 49.56 | 1.757 / 47.9 | element 6 |
| 11 | -50.46 | 6.13 | 1.54869 / 45.6 | element 7 |
| 12 | -168.46 | 7.48 | air |  |
| 13 | -142.49 | 7.36 | 1.80518 / 25.4 | element 8 |
| 14 | 188.98 | 8.63 | air |  |
| 15 | -458.37 | 14.84 | 1.618 / 63.4 | element 9 |
| 16 | -82.77 | 0.74 | air |  |
| 17 | 690.6 | 19.05 | 1.56873 / 63.1 | element 10 |
| 18 | -121.91 | 159.735753 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.598 | mm | 0.05 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 159.736). The
  patent means something else, or the number was misread.
