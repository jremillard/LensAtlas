# Projection lens, 5 elements, 135 mm, f/5.6

- lens: US5519537A/embodiment-14
- source: US5519537A
- example: Embodiment 14, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135
- f_number: 5.6
- half_field_deg: 21.4
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 135 mm at f/5.6, with a half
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
| 1 | 196.4983 | 3.4 | 1.622994 / 58.12 | element 1 |
| 2 | 57.2198 | 58.64 | air |  |
| 3 | 84.98313 | 8.51 | 1.639803 / 34.57 | element 2 |
| 4 | -210.9885 | 15.16 | air |  |
| 5 | infinity | 11.38 | air | stop |
| 6 | -66.51264 | 10 | 1.784715 / 25.7 | element 3 |
| 7 | 168.8191 | 6.08 | air |  |
| 8 | -110.9435 | 6.08 | 1.622994 / 58.12 | element 4 |
| 9 | -65.54149 | 0.3 | air |  |
| 10 | 609.0539 | 9.45 | 1.677901 / 55.52 | element 5 |
| 11 | -77.57952 | 196.115192 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | lens table of Embodiment 14 in text.md |
| f_element1 | focal length of element 1 in air |  | -130.27 | mm | 1.04 | printed | lens table of Embodiment 14 in text.md |
| f_element2 | focal length of element 2 in air |  | 95.12 | mm | 0.761 | printed | lens table of Embodiment 14 in text.md |
| f_element3 | focal length of element 3 in air |  | 678.42 | mm | 5.43 | printed | lens table of Embodiment 14 in text.md |
| bf | paraxial focus from the last surface of the table |  | 200 | mm | 0.8 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -59.689), `bf` (calculated 196.115). The patent means something else, or the number was misread.
