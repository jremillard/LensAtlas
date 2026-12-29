# Projection lens, 5 elements, 130 mm, f/5.6

- lens: US5519537A/embodiment-11
- source: US5519537A
- example: Embodiment 11, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 130
- f_number: 5.6
- half_field_deg: 22.14
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 130 mm at f/5.6, with a half
field of 22.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.14 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 192.60347 | 3.2 | 1.622994 / 58.12 | element 1 |
| 2 | 56.14707 | 55.61 | air |  |
| 3 | 90.54577 | 8.37 | 1.639803 / 34.57 | element 2 |
| 4 | -153.85212 | 18.05 | air |  |
| 5 | infinity | 5.38 | air | stop |
| 6 | -60.09243 | 19.31 | 1.784715 / 25.7 | element 3 |
| 7 | 210.22004 | 3.83 | air |  |
| 8 | -96.61431 | 5.85 | 1.622994 / 58.12 | element 4 |
| 9 | -61.39003 | 0.3 | air |  |
| 10 | 1045.8967 | 9.1 | 1.677901 / 55.52 | element 5 |
| 11 | -72.99371 | 191.044156 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 130 | mm | 0.52 | printed | lens table of Embodiment 11 in text.md |
| f_element1 | focal length of element 1 in air |  | -127.84 | mm | 1.02 | printed | lens table of Embodiment 11 in text.md |
| f_element2 | focal length of element 2 in air |  | 89.69 | mm | 0.718 | printed | lens table of Embodiment 11 in text.md |
| f_element3 | focal length of element 3 in air |  | 660.64 | mm | 5.29 | printed | lens table of Embodiment 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 195 | mm | 0.78 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -57.7411), `bf` (calculated 191.044). The patent means something else, or the number was misread.
