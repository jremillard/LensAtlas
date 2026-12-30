# Camera lens, 5 elements, 72.78 mm, f/2.8

- lens: US7253972B2/embodiment-5
- source: US7253972B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 72.78
- f_number: 2.8
- half_field_deg: not given
- magnification: -0.383
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Telephoto lens system". It has 5 elements with
spherical surfaces only. The focal length is 72.78 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 250.208 from surface 1.
- Stop: 11.587 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.645 | 11 | 1.48749 / 70.2 | element 1 |
| 2 | -302.856 | 2.76 | air |  |
| 3 | 18.112 | 1.5 | 1.6968 / 56.5 | element 2 |
| 4 | 11.699 | 6 | 1.497 / 81.6 | element 3 |
| 5 | 30.225 | 2.64 | air |  |
| 6 | -32.198 | 0.9 | 1.64769 / 33.8 | element 4 |
| 7 | 19.645 | 14.13 | air |  |
| 8 | 89.622 | 3.92 | 1.804 / 46.6 | element 5 |
| 9 | -55.829 | 1 | air |  |
| 10 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 11 | infinity | 57.1494 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.78 | mm | 0.291 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface with power |  | 57.17 | mm | 0.229 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 31.0228). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.383, like the distance of the
  image.
