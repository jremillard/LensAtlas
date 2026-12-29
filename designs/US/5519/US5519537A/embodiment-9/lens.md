# Projection lens, 5 elements, 135.03 mm, f/5.6

- lens: US5519537A/embodiment-9
- source: US5519537A
- example: Embodiment 9, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.03
- f_number: 5.6
- half_field_deg: 21.4
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 135.03 mm at f/5.6, with a half
field of 21.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 230.19 | 3.4 | 1.622994 / 58.12 | element 1 |
| 2 | 55.63 | 54.14 | air |  |
| 3 | 91.55 | 8.51 | 1.639803 / 34.57 | element 2 |
| 4 | -159.65 | 16.47 | air |  |
| 5 | infinity | 8.01 | air | stop |
| 6 | -64 | 19 | 1.784715 / 25.7 | element 3 |
| 7 | 212.2 | 3.63 | air |  |
| 8 | -114.95 | 6.08 | 1.622994 / 58.12 | element 4 |
| 9 | -66.81 | 0.3 | air |  |
| 10 | 1215.067 | 9.45 | 1.677901 / 55.52 | element 5 |
| 11 | -76.29 | 203.03054 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135.03 | mm | 0.54 | printed | lens table of Embodiment 9 in text.md |
| f_element1 | focal length of element 1 in air |  | -118.16 | mm | 0.945 | printed | lens table of Embodiment 9 in text.md |
| f_element2 | focal length of element 2 in air |  | 91.54 | mm | 0.732 | printed | lens table of Embodiment 9 in text.md |
| f_element3 | focal length of element 3 in air |  | 642.33 | mm | 5.14 | printed | lens table of Embodiment 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 207.13 | mm | 0.829 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -60.8203), `bf` (calculated 203.031). The patent means something else, or the number was misread.
