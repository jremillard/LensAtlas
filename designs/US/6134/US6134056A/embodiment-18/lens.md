# Endoscope objective, 3 elements, 1 mm, f/3.84

- lens: US6134056A/embodiment-18
- source: US6134056A
- example: Embodiment 18, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.84
- half_field_deg: 56.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/3.84,
with a half field of 56.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3388 | 1.51633 / 64.15 | element 1 |
| 2 | 1.3128 | 0.1762 | air |  |
| 3 | infinity | 1.0807 | 1.883 / 40.78 | element 2, stop |
| 4 | -1.0778 | 0.0957 | air |  |
| 5 | 3.2709 | 0.6702 | 1.883 / 40.78 | element 3 |
| 6 | infinity | 0.0508 | air |  |
| 7 | infinity | 0.6777 | 1.514 / 75 |  |
| 8 | infinity | 0.7198 | 1.51633 / 64.15 |  |
| 9 | infinity | -0.097927 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 18 in text.md |
| ih | image height of the chief ray, magnitude | 56.5 deg | 0.847 | mm | 0.0169 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.822669). The
  patent means something else, or the number was misread.
