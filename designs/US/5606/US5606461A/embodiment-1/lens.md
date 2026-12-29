# Camera lens, 3 elements, 100 mm, f/4.5

- lens: US5606461A/embodiment-1
- source: US5606461A
- example: Embodiment 1, in text.md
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
| 1 | 30.304 | 10.8104 | 1.7725 / 49.68 | element 1 |
| 2 | 68.1714 | 3.0887 | air |  |
| 3 | -108.4094 | 3.4748 | 1.584 / 31 | element 2 |
| 4 | 25.5088 | 4.247 | air |  |
| 5 | 49.5272 | 6.9496 | 1.5357 / 40.58 | element 3 |
| 6 | -56.8243 | 3.4748 | air |  |
| 7 | infinity | 74.867 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface with power |  | 79.348 | mm | 0.317 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 78.3418). The
  patent means something else, or the number was misread.
