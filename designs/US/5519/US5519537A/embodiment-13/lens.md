# Projection lens, 5 elements, 124 mm, f/5.6

- lens: US5519537A/embodiment-13
- source: US5519537A
- example: Embodiment 13, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 124
- f_number: 5.6
- half_field_deg: 23.11
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 124 mm at f/5.6, with a half
field of 23.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.11 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.53277 | 3.2 | 1.622994 / 58.12 | element 1 |
| 2 | 53.80899 | 58.39 | air |  |
| 3 | 87.37497 | 8.35 | 1.639803 / 34.57 | element 2 |
| 4 | -146.75123 | 16.61 | air |  |
| 5 | infinity | 5.68 | air | stop |
| 6 | -58.63709 | 18 | 1.784715 / 25.7 | element 3 |
| 7 | 198.95983 | 3.2 | air |  |
| 8 | -99.27478 | 5.58 | 1.622994 / 58.12 | element 4 |
| 9 | -61.02115 | 0.3 | air |  |
| 10 | 1436.68281 | 8.68 | 1.677901 / 55.52 | element 5 |
| 11 | -70.35745 | 186.242414 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 124 | mm | 0.496 | printed | lens table of Embodiment 13 in text.md |
| f_element1 | focal length of element 1 in air |  | -120.21 | mm | 0.962 | printed | lens table of Embodiment 13 in text.md |
| f_element2 | focal length of element 2 in air |  | 86.22 | mm | 0.69 | printed | lens table of Embodiment 13 in text.md |
| f_element3 | focal length of element 3 in air |  | 820.5 | mm | 6.56 | printed | lens table of Embodiment 13 in text.md |
| bf | paraxial focus from the last surface of the table |  | 190 | mm | 0.76 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -55.9942), `bf` (calculated 186.242). The patent means something else, or the number was misread.
