# Endoscope objective, 6 elements, 1 mm, f/3.23

- lens: US4674844A/embodiment-3
- source: US4674844A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.23
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.23, with
a half field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3923 | 0.299 | 1.51633 / 64.15 | element 1 |
| 2 | 0.5981 | 1.083 | air |  |
| 3 | 2.5608 | 0.299 | 1.741 / 52.68 | element 2 |
| 4 | infinity | 0.299 | 1.741 / 52.68 | element 3, stop |
| 5 | -1.6972 | 0.0598 | air |  |
| 6 | 2.4832 | 0.2392 | 1.71736 / 29.51 | element 4 |
| 7 | 1.0766 | 1.0391 | 1.713 / 53.84 | element 5 |
| 8 | -2.0701 | 0.3069 | air |  |
| 9 | -0.7419 | 0.299 | 1.72825 / 28.46 | element 6 |
| 10 | -2.4014 | 0.276741 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| ih | image height of the chief ray, magnitude | 57.0 deg | 1.1914 | mm | 0.0238 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 1.10056). The
  patent means something else, or the number was misread.
