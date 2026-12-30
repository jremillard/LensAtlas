# Converter lens, 12 elements, -53.66 mm, f/2

- lens: US6069736A/embodiment-3
- source: US6069736A
- example: Embodiment 3, in text.md
- type: converter lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -53.66
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Anti-vibration lens
attachment". It has 12 elements with spherical surfaces only. The focal length is -53.66 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -262.604 | 5 | 1.83481 / 42.7 | element 1 |
| 2 | -18.282 | 1.376 | air |  |
| 3 | 20.743 | 7.66 | 1.6968 / 55.5 | element 2 |
| 4 | -14.308 | 3.987 | 1.6398 / 34.5 | element 3 |
| 5 | 13.256 | 5.449 | air |  |
| 6 | -8.174 | 2.784 | 1.68893 / 31.1 | element 4 |
| 7 | 335.476 | 7.468 | 1.618 / 63.4 | element 5 |
| 8 | -15.05 | 2.818 | air |  |
| 9 | -189.757 | 3.779 | 1.804 / 46.6 | element 6 |
| 10 | -29.93 | 0.5 | air |  |
| 11 | infinity | 10 | air | stop in the patent, stop |
| 12 | 100 | 2.6 | 1.48749 / 70.2 | 11 in the patent, element 7 |
| 13 | -100 | 6.843 | air | 12 in the patent |
| 14 | 14.208 | 7 | 1.618 / 63.4 | 13 in the patent, element 8 |
| 15 | 18.989 | 3 | 1.53172 / 48.9 | 14 in the patent, element 9 |
| 16 | 9.251 | 5.872 | air | 15 in the patent |
| 17 | -12.15 | 6 | 1.69895 / 30.1 | 16 in the patent, element 10 |
| 18 | 26.622 | 5.888 | 1.618 / 63.4 | 17 in the patent, element 11 |
| 19 | -18.921 | 1.678 | air | 18 in the patent |
| 20 | 35.122 | 4.339 | 1.83481 / 42.7 | 19 in the patent, element 12 |
| 21 | -80.998 | 0 | air | 20 in the patent |
| 22 | infinity | 3.5 | 1.51633 / 64.1 | 21 in the patent |
| 23 | infinity | 93.222929 | air | 22 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -53.66 | mm | 0.215 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 25.07 | mm | 0.1 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 93.2229). The
  patent means something else, or the number was misread.
