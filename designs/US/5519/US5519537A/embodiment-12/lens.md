# Projection lens, 5 elements, 123.99 mm, f/5.6

- lens: US5519537A/embodiment-12
- source: US5519537A
- example: Embodiment 12, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 123.99
- f_number: 5.6
- half_field_deg: 23.1
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 123.99 mm at f/5.6, with a half
field of 23.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 242.75768 | 3.2 | 1.658435 / 50.85 | element 1 |
| 2 | 58.63218 | 50.56 | air |  |
| 3 | 92.60793 | 15.41 | 1.647693 / 33.84 | element 2 |
| 4 | -146.28866 | 20.95 | air |  |
| 5 | infinity | 2.92 | air | stop |
| 6 | -53.01434 | 19 | 1.755198 / 27.53 | element 3 |
| 7 | 189.63693 | 3.44 | air |  |
| 8 | -82.96672 | 5.56 | 1.622994 / 58.12 | element 4 |
| 9 | -55.02751 | 0.3 | air |  |
| 10 | 265.66035 | 8.65 | 1.589128 / 61.25 | element 5 |
| 11 | -65.22552 | 186.249736 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 123.99 | mm | 0.496 | printed | lens table of Embodiment 12 in text.md |
| f_element1 | focal length of element 1 in air |  | -117.67 | mm | 0.941 | printed | lens table of Embodiment 12 in text.md |
| f_element2 | focal length of element 2 in air |  | 89.22 | mm | 0.714 | printed | lens table of Embodiment 12 in text.md |
| f_element3 | focal length of element 3 in air |  | 457 | mm | 3.66 | printed | lens table of Embodiment 12 in text.md |
| bf | paraxial focus from the last surface of the table |  | 189.99 | mm | 0.76 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -53.0741), `bf` (calculated 186.25). The patent means something else, or the number was misread.
