# Projection lens, 5 elements, 135.02 mm, f/5.6

- lens: US5519537A/embodiment-8
- source: US5519537A
- example: Embodiment 8, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.02
- f_number: 5.6
- half_field_deg: 21.4
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 135.02 mm at f/5.6, with a half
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
| 1 | 231.05531 | 3.4 | 1.622994 / 58.12 | element 1 |
| 2 | 55.67938 | 54.14 | air |  |
| 3 | 91.35753 | 8.51 | 1.639803 / 34.57 | element 2 |
| 4 | -159.79829 | 16.47 | air |  |
| 5 | infinity | 8.01 | air | stop |
| 6 | -64.0587 | 19 | 1.784715 / 25.7 | element 3 |
| 7 | 210.74404 | 3.63 | air |  |
| 8 | -114.58499 | 6.08 | 1.622994 / 58.12 | element 4 |
| 9 | -66.74842 | 0.3 | air |  |
| 10 | 1180.48627 | 9.45 | 1.677901 / 55.52 | element 5 |
| 11 | -76.32334 | 202.915346 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135.02 | mm | 0.54 | printed | lens table of Embodiment 8 in text.md |
| f_element1 | focal length of element 1 in air |  | -118.15 | mm | 0.945 | printed | lens table of Embodiment 8 in text.md |
| f_element2 | focal length of element 2 in air |  | 91.45 | mm | 0.732 | printed | lens table of Embodiment 8 in text.md |
| f_element3 | focal length of element 3 in air |  | 645.9 | mm | 5.17 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 207 | mm | 0.828 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -60.7567), `bf` (calculated 202.915). The patent means something else, or the number was misread.
