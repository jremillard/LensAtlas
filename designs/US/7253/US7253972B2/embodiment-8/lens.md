# Camera lens, 6 elements, 72.83 mm, f/2.8

- lens: US7253972B2/embodiment-8
- source: US7253972B2
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 72.83
- f_number: 2.8
- half_field_deg: not given
- magnification: -0.392
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Telephoto lens system". It has 6 elements with
spherical surfaces only. The focal length is 72.83 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 249.883 from surface 1.
- Stop: 7.96 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.945 | 8.6 | 1.48749 / 70.2 | element 1 |
| 2 | 129.666 | 6.18 | air |  |
| 3 | 21.877 | 5.26 | 1.48749 / 70.2 | element 2 |
| 4 | -24.813 | 0.9 | 1.72151 / 29.2 | element 3 |
| 5 | 107.743 | 3.6 | air |  |
| 6 | -18.872 | 0.9 | 1.7432 / 49.3 | element 4 |
| 7 | -137.371 | 4.86 | 1.51633 / 64.1 | element 5 |
| 8 | 16.315 | 9.46 | air |  |
| 9 | 46.967 | 2.24 | 1.65844 / 50.9 | element 6 |
| 10 | -36.144 | 1 | air |  |
| 11 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 12 | infinity | 51.6065 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.83 | mm | 0.291 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface with power |  | 51.59 | mm | 0.206 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 24.8087). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.392, like the distance of the
  image.
