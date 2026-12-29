# Endoscope objective, 6 elements, 1 mm, f/2.59

- lens: US4877314A/embodiment-3
- source: US4877314A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.59
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.59,
with a half field of 17.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10.543 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.7504 | 0.3347 | 1.51633 / 64.15 | element 1 |
| 2 | infinity | 0.0474 | air |  |
| 3 | infinity | 2.1165 | 1.883 / 40.78 |  |
| 4 | infinity | 0.0185 | air | stop |
| 5 | -26.3574 | 0.1054 | 1.51633 / 64.15 | element 2 |
| 6 | 26.3574 | 0.087 | air |  |
| 7 | infinity | 0.1318 | 1.883 / 40.78 |  |
| 8 | infinity | 0.4264 | air |  |
| 9 | infinity | 0.427 | 1.72916 / 54.68 | element 3 |
| 10 | -0.7156 | 0.1397 | 1.84666 / 23.78 | element 4 |
| 11 | -1.0543 | 0.0395 | air |  |
| 12 | 1.4365 | 0.5245 | 1.58913 / 60.97 | element 5 |
| 13 | -0.8092 | 0.1634 | 1.84666 / 23.78 | element 6 |
| 14 | -1.8187 | 0.4302 | air |  |
| 15 | infinity | 0.1845 | 1.51633 / 64.15 |  |
| 16 | infinity | 0.00793 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| ih | image height of the chief ray, magnitude | 17.5 deg | 0.2992 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: the patent prints S, the object distance, with a minus sign. The image of that object
  falls on the last surface.
- **Doubtful values:** a paraxial calculation gives another value than this: `ih` (calculated
  0.3087). The difference of 3% can be distortion.
