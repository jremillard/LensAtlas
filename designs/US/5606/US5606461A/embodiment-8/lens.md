# Camera lens, 3 elements, 100 mm, f/4.5

- lens: US5606461A/embodiment-8
- source: US5606461A
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Behind stop triplet lens". It has 3 elements
with spherical surfaces only. The focal length is 100 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.1521 | 10.2541 | 1.77279 / 49.44 | element 1 |
| 2 | 60.4801 | 3.0762 | air |  |
| 3 | -107.3768 | 3.6915 | 1.58518 / 30.24 | element 2 |
| 4 | 27.381 | 3.8966 | air |  |
| 5 | 52.0172 | 5.7423 | 1.5357 / 40.58 | element 3 |
| 6 | -53.1913 | 3.6912 | air |  |
| 7 | infinity | 76.2908 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface with power |  | 78.796 | mm | 0.315 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 79.9825). The
  patent means something else, or the number was misread.
