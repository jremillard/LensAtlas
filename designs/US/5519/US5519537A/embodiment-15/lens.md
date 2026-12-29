# Projection lens, 5 elements, 135.01 mm, f/5.6

- lens: US5519537A/embodiment-15
- source: US5519537A
- example: Embodiment 15, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.01
- f_number: 5.6
- half_field_deg: 21.4
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 135.01 mm at f/5.6, with a half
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
| 1 | 198.5831 | 3.4 | 1.622994 / 58.12 | element 1 |
| 2 | 56.64689 | 56.64 | air |  |
| 3 | 86.00154 | 8.51 | 1.639803 / 34.57 | element 2 |
| 4 | -199.9863 | 13.72 | air |  |
| 5 | infinity | 13.5 | air | stop |
| 6 | -67.78859 | 10 | 1.805182 / 25.39 | element 3 |
| 7 | 184.9958 | 7.41 | air |  |
| 8 | -133.9877 | 6.08 | 1.617997 / 63.4 | element 4 |
| 9 | -68.32479 | 0.3 | air |  |
| 10 | 1404.788 | 9.45 | 1.712999 / 53.94 | element 5 |
| 11 | -82.25062 | 195.879602 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135.01 | mm | 0.54 | printed | lens table of Embodiment 15 in text.md |
| f_element1 | focal length of element 1 in air |  | -127.88 | mm | 1.02 | printed | lens table of Embodiment 15 in text.md |
| f_element2 | focal length of element 2 in air |  | 94.46 | mm | 0.756 | printed | lens table of Embodiment 15 in text.md |
| f_element3 | focal length of element 3 in air |  | 618.96 | mm | 4.95 | printed | lens table of Embodiment 15 in text.md |
| bf | paraxial focus from the last surface of the table |  | 199.99 | mm | 0.8 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -60.5449), `bf` (calculated 195.88). The patent means something else, or the number was misread.
