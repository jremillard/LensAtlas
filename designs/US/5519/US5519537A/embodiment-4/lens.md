# Projection lens, 5 elements, 135 mm, f/5.6

- lens: US5519537A/embodiment-4
- source: US5519537A
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135
- f_number: 5.6
- half_field_deg: 20.93
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 135 mm at f/5.6, with a half
field of 20.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.93 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 279.54124 | 3.2 | 1.516798 / 64.2 | element 1 |
| 2 | 56.41875 | 47.86 | air |  |
| 3 | 124.91878 | 7.63 | 1.647693 / 33.84 | element 2 |
| 4 | -159.3889 | 22.28 | air |  |
| 5 | infinity | 4.19 | air | stop |
| 6 | -56.39065 | 21 | 1.755198 / 27.53 | element 3 |
| 7 | 353.65763 | 3.06 | air |  |
| 8 | -101.64939 | 6.06 | 1.620408 / 60.34 | element 4 |
| 9 | -59.4899 | 0.3 | air |  |
| 10 | 568.32422 | 9.43 | 1.60311 / 60.69 | element 5 |
| 11 | -70.31433 | 202.892654 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -136.94 | mm | 1.1 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | 108.52 | mm | 0.868 | printed | lens table of Embodiment 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 315.1 | mm | 2.52 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 207 | mm | 0.828 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -63.0127), `bf` (calculated 202.893). The patent means something else, or the number was misread.
