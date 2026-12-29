# Endoscope objective, 6 elements, 1 mm, f/2.52

- lens: US4877314A/embodiment-2
- source: US4877314A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.52
- half_field_deg: 9.81
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.52,
with a half field of 9.81 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5.5999 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.806 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.805 | 0.1778 | 1.51633 / 64.15 | element 1 |
| 2 | infinity | 0.0252 | air |  |
| 3 | infinity | 1.1242 | 1.883 / 40.78 |  |
| 4 | infinity | 0.0098 | air | stop |
| 5 | -1.4451 | 0.056 | 1.51633 / 64.15 | element 2 |
| 6 | 1.4451 | 0.0462 | air |  |
| 7 | infinity | 0.07 | 1.883 / 40.78 |  |
| 8 | infinity | 0.2542 | air |  |
| 9 | infinity | 0.2268 | 1.72916 / 54.68 | element 3 |
| 10 | -0.3801 | 0.0742 | 1.84666 / 23.78 | element 4 |
| 11 | -0.56 | 0.021 | air |  |
| 12 | 0.763 | 0.2786 | 1.58913 / 60.97 | element 5 |
| 13 | -0.4298 | 0.0868 | 1.84666 / 23.78 | element 6 |
| 14 | -0.966 | 0.2008 | air |  |
| 15 | infinity | 0.098 | 1.51633 / 64.15 |  |
| 16 | infinity | 0.004055 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 9.806 deg | 0.1589 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: the patent prints S, the object distance, with a minus sign. The image of that object
  falls on the last surface.
