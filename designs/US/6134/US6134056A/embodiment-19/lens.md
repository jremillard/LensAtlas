# Endoscope objective, 3 elements, 1 mm, f/3.87

- lens: US6134056A/embodiment-19
- source: US6134056A
- example: Embodiment 19, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.87
- half_field_deg: 56.65
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/3.87,
with a half field of 56.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.295 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.1032 | air |  |
| 3 | -1.7041 | 0.4235 | 1.883 / 40.78 | element 1 |
| 4 | infinity | 0.0442 | air |  |
| 5 | infinity | 0.6362 | 1.72916 / 54.68 | element 2, stop |
| 6 | -1.1005 | 0.0737 | air |  |
| 7 | 1.8071 | 0.4135 | 1.883 / 40.78 | element 3 |
| 8 | infinity | 0.0442 | air |  |
| 9 | infinity | 0.5899 | 1.514 / 75 |  |
| 10 | infinity | 0.0442 | air |  |
| 11 | infinity | 1.0324 | 1.51633 / 64.15 |  |
| 12 | infinity | -0.075099 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 19 in text.md |
| ih | image height of the chief ray, magnitude | 56.65 deg | 0.782 | mm | 0.0156 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.756596). The
  patent means something else, or the number was misread.
